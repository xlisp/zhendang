(ns oscillator-model
  "用 Clojure 函数式思维与 EDN 数据建模：5V 输入、20MHz 50Ω 分立晶体振荡器
   运行方式：clojure -M sim/oscillator_model.clj
   或在 REPL 中 load-file 后交互式做“删掉某一级会怎样”的实验！")

;; ============================================================================
;; 0. 极简复数运算（用来精确计算 20MHz/40MHz/60MHz 下的电容/电感阻抗与滤波）
;;    复数直接用二元向量 [re im] 表示，非常 Clojure！
;; ============================================================================
(defn c+ [[a b] [c d]] [(+ a c) (+ b d)])
(defn c- [[a b] [c d]] [(- a c) (- b d)])
(defn c* [[a b] [c d]] [(- (* a c) (* b d)) (+ (* a d) (* b c))])
(defn c-inv [[a b]]
  (let [den (+ (* a a) (* b b))]
    [(/ a den) (/ (- b) den)]))
(defn cdiv [z1 z2] (c* z1 (c-inv z2)))
(defn c-abs [[a b]] (Math/hypot a b))
(defn c-par [z1 z2] (c-inv (c+ (c-inv z1) (c-inv z2))))

(defn z-res [r] [r 0.0])
(defn z-cap [c f] [0.0 (/ -1.0 (* 2.0 Math/PI f c))])
(defn z-ind [l f q-at-20m]
  (let [r-loss (/ (* 2.0 Math/PI 20.0e6 l) q-at-20m)]
    [r-loss (* 2.0 Math/PI f l)]))

(defn to-db [gain] (* 20.0 (Math/log10 (max 1.0e-12 gain))))

;; ============================================================================
;; 1. 整张 schematic.svg 的声明式 EDN 表示（Code as Data!）
;;    原理图上的 39 颗元器件本质上就是一张不可变图数据：节点(Net) + 元件(Edge)
;; ============================================================================
(def circuit-edn
  {:spec {:vcc 5.0 :f0-hz 20.0e6 :z0-ohm 50.0 :bjt "MMBT3904"}
   :power-context
   {:entry-filter  [[:J1  :conn-2pin   {:pins [:5V_IN :GND]}]
                    [:C1  :cap-10uF    {:between [:5V_IN :GND] :role "低频大水缸"}]
                    [:FB1 :bead-120R   {:between [:5V_IN :VCC] :role "入口高频消音棉"}]
                    [:C2  :cap-100nF   {:between [:VCC :GND]   :role "中高频退耦"}]
                    [:C3  :cap-1nF     {:between [:VCC :GND]   :role "超高频退耦"}]]
    :osc-vip-rail  [[:FB2 :bead-120R   {:between [:VCC :VCC_OSC] :role "隔离Q3大电流噪声"}]
                    [:C6  :cap-100nF   {:between [:VCC_OSC :GND] :role "Q1交流地+滤波"}]
                    [:C7  :cap-1nF     {:between [:VCC_OSC :GND] :role "Q1超高频交流地"}]]
    :q3-local-pool [[:C15 :cap-100nF   {:between [:VCC :GND] :role "Q3随身水壶"}]
                    [:C16 :cap-1nF     {:between [:VCC :GND] :role "Q3高频瞬态水壶"}]]}

   :stages
   [{:stage :stage-1-colpitts-osc
     :analogy "数据源 (lazy-seq / 带限幅的递归正反馈生成器)"
     :components [[:Y1  :xtal-20MHz-18pF {:between [:B1 :X_MID]}]
                  [:CT1 :trimmer-10-50pF {:between [:X_MID :GND] :nom 39e-12}]
                  [:C4  :cap-33pF-C0G    {:between [:B1 :E1]}]
                  [:C5  :cap-82pF-C0G    {:between [:E1 :GND]}]
                  [:R1  :res-15k         {:between [:VCC_OSC :B1]}]
                  [:R2  :res-10k         {:between [:B1 :GND]}]
                  [:R3  :res-1.8k        {:between [:E1 :GND]}]
                  [:Q1  :npn-MMBT3904    {:c :VCC_OSC :b :B1 :e :E1}]]}

    {:stage :stage-2-ce-buffer
     :analogy "第一道单向隔离墙 + 线性放大器 (map #(* 3.2 %))"
     :components [[:C8  :cap-68pF-C0G    {:between [:E1 :B2] :role "隔直轻取样"}]
                  [:R4  :res-15k         {:between [:VCC :B2]}]
                  [:R5  :res-6.8k        {:between [:B2 :GND]}]
                  [:R8  :res-390         {:between [:VCC :C2]}]
                  [:R6  :res-82          {:between [:E2 :E2_MID] :role "交流负反馈"}]
                  [:R7  :res-120         {:between [:E2_MID :GND]}]
                  [:C9  :cap-100nF       {:between [:E2_MID :GND] :role "交流旁路R7"}]
                  [:Q2  :npn-MMBT3904    {:c :C2 :b :B2 :e :E2}]]}

    {:stage :stage-3-emitter-follower-and-match
     :analogy "第二道隔离墙 + 阻抗适配器 (390Ω -> 6Ω -> 50Ω)"
     :components [[:C10 :cap-10nF        {:between [:C2 :B3] :role "级间隔直"}]
                  [:R9  :res-4.7k        {:between [:VCC :B3]}]
                  [:R10 :res-4.7k        {:between [:B3 :GND]}]
                  [:R11 :res-120         {:between [:E3 :GND] :role "13.4mA甲类偏置"}]
                  [:Q3  :npn-MMBT3904    {:c :VCC :b :B3 :e :E3}]
                  [:C11 :cap-100nF       {:between [:E3 :M_MID] :role "输出隔直"}]
                  [:R12 :res-43-1%       {:between [:M_MID :LPF_IN] :role "6Ω+43Ω≈50Ω"}]]}

    {:stage :stage-4-chebyshev-lpf-5th
     :analogy "频域 filter: (filter #(< (:freq %) 23MHz))"
     :components [[:C12 :cap-180pF-C0G   {:between [:LPF_IN :GND]}]
                  [:L1  :ind-470nH-Q40   {:between [:LPF_IN :LPF_M]}]
                  [:C13 :cap-330pF-C0G   {:between [:LPF_M :GND]}]
                  [:L2  :ind-470nH-Q40   {:between [:LPF_M :RF_OUT]}]
                  [:C14 :cap-180pF-C0G   {:between [:RF_OUT :GND]}]
                  [:J2  :sma-50ohm       {:sig :RF_OUT :gnd :GND}]]}]})

;; ============================================================================
;; 2. 直流偏置求解器 = 每个三极管“上电初始化自己的 let 局部工作点”
;; ============================================================================
(def bjt-params {:vcc 5.0 :vt 0.02585 :is 6.734e-15 :beta 200.0})

(defn solve-bjt-dc
  "用 Clojure 的 iterate 不动点迭代求解 MMBT3904 直流工作点（与 verify_oscillator.py 一致）"
  [{:keys [ra rb re-dc rc] :or {rc 0.0}}]
  (let [{:keys [vcc vt is beta]} bjt-params
        vth (* vcc (/ rb (+ ra rb)))
        rth (/ (* ra rb) (+ ra rb))
        step (fn [vbe]
               (let [ie (max 1.0e-9 (/ (- vth vbe) (+ re-dc (/ rth (inc beta)))))
                     ic (* ie (/ beta (inc beta)))
                     vbe-new (* vt (Math/log (/ ic is)))]
                 (* 0.5 (+ vbe vbe-new))))
        vbe (nth (iterate step 0.68) 30)
        ie  (/ (- vth vbe) (+ re-dc (/ rth (inc beta))))
        ic  (* ie (/ beta (inc beta)))
        ib  (/ ie (inc beta))
        vb  (- vth (* ib rth))
        ve  (* ie re-dc)
        vc  (- vcc (* ic rc))]
    {:vb-v vb :ve-v ve :vc-v vc :vce-v (- vc ve)
     :ie-ma (* 1000.0 ie) :gm (/ ic vt) :re-int (/ vt ic)}))

;; ============================================================================
;; 3. 把整条电路写成 Clojure 线程宏 -> 流水线！
;;    每一级都是一个函数：接收上一级的信号 map，返回经过本级变换的新信号 map
;; ============================================================================
(defn stage1-colpitts-osc
  "第 1~4 集：Q1 晶体振荡核心（数据源 / 产生 20MHz 信号与原始谐波）"
  [{:keys [ct1-pf] :or {ct1-pf 39.0}}]
  (let [dc (solve-bjt-dc {:ra 15e3 :rb 10e3 :re-dc 1.8e3 :rc 0.0})
        ;; 振荡器端口自身等效电容约 32.1 pF，与微调电容 CT1 串联得到有效负载电容
        c-osc-pf 32.1
        cl-eff-pf (/ (* c-osc-pf ct1-pf) (+ c-osc-pf ct1-pf))
        ;; 晶振牵引公式：相对 18pF 标称点的 ppm 频偏（Cm=12fF, C0=4pF）
        pull-ppm (* 1.0e6 0.5 0.012 (- (/ 1.0 (+ 4.0 cl-eff-pf))
                                       (/ 1.0 (+ 4.0 18.0))))]
    {:stage :stage1-q1-osc
     :status :oscillating
     :dc dc
     :dc-offset-v (:ve-v dc)
     :freq-mhz (+ 20.0 (* 20.0 (/ pull-ppm 1.0e6)))
     :pull-ppm pull-ppm
     :cl-eff-pf cl-eff-pf
     ;; Q1 在 E1 点轻载时输出约 0.56 Vpp，但自身极怕重负载（需 Z_load >= 300Ω 才不拖垮起振）
     :vpp-open 0.56
     :z-out 180.0
     :min-safe-load-z 300.0
     ;; BJT 自限幅天然带有二次/三次谐波（与非线性时域仿真一致）
     :harmonics-dbc {20e6 0.0, 40e6 -13.0, 60e6 -24.8}}))

(defn stage2-ce-buffer
  "第 5 集：Q2 共射缓冲放大级（第一道隔离墙 + 3.2× 线性电压放大）"
  [sig]
  (let [dc (solve-bjt-dc {:ra 15e3 :rb 6.8e3 :re-dc (+ 82.0 120.0) :rc 390.0})
        ;; R6=82Ω 未旁路，R7=120Ω 被 C9 交流短路 -> 输入阻抗约 650Ω，对 Q1 很轻！
        z-in 650.0
        ;; 电压增益 Av ≈ R8 / (R6 + re_int) 计入轻耦合折算约 3.2x
        gain 3.2]
    (-> sig
        (assoc :stage :stage2-q2-ce
               :dc dc
               :dc-offset-v (:vc-v dc)
               :vpp-open (* (:vpp-open sig) gain)
               :z-out 390.0            ;; 痛点：集电极负载电阻 R8=390Ω 导致输出内阻高达 390Ω
               :min-safe-load-z 50.0
               :prev-load-z z-in))))

(defn stage3-emitter-follower
  "第 6 集：Q3 射极跟随器（第二道隔离墙 + 阻抗降维大力士：390Ω -> ~6Ω）"
  [sig]
  (let [dc (solve-bjt-dc {:ra 4.7e3 :rb 4.7e3 :re-dc 120.0 :rc 0.0})
        ;; 射极跟随器输出内阻 ≈ re_int + (R_source || R9 || R10) / beta ≈ 5~7Ω
        z-out-q3 (+ (:re-int dc) (/ 330.0 201.0))
        ;; 电压增益略小于 1（约 0.96），但电流驱动能力暴涨 100 倍
        gain 0.96]
    (-> sig
        (assoc :stage :stage3-q3-ef
               :dc dc
               :dc-offset-v (:ve-v dc)
               :vpp-open (* (:vpp-open sig) gain)
               :z-out z-out-q3))))

(defn dc-block-and-50r-match
  "第 7 集：C11 (100nF) 隔直 + R12 (43Ω) 串联凑齐 50Ω 标准射频源内阻"
  [sig]
  (-> sig
      (assoc :stage :stage3-50r-match
             :dc-offset-v 0.0          ;; C11 拦住 1.61V 直流！
             :z-out (+ (:z-out sig) 43.0)))) ;; ~6Ω + 43Ω ≈ 49Ω

(defn lpf-5th-gain-at
  "第 8 集精确复数计算：5 阶 π-π 低通滤波器 (180p-470n-330p-470n-180p) 在频率 f 的电压传输比"
  [f z-src r-load]
  (let [z-c12 (z-cap 180e-12 f)
        z-l1  (z-ind 470e-9 f 40.0)
        z-c13 (z-cap 330e-12 f)
        z-l2  (z-ind 470e-9 f 40.0)
        z-c14 (z-cap 180e-12 f)
        ;; 从右往左递归折叠（就像 reduce-right！）
        z-out-node (c-par (z-res r-load) z-c14)
        z-branch2  (c+ z-l2 z-out-node)
        z-mid-node (c-par z-c13 z-branch2)
        z-branch1  (c+ z-l1 z-mid-node)
        z-in-node  (c-par z-c12 z-branch1)
        ;; 每一步分压相乘：V_in/V_open * V_mid/V_in * V_out/V_mid
        h0 (cdiv z-in-node (c+ (z-res z-src) z-in-node))
        h1 (cdiv z-mid-node z-branch1)
        h2 (cdiv z-out-node z-branch2)]
    ;; 返回相对纯 50Ω 匹配直通 (0.5) 的插入增益比，用于算 dB 衰减
    (* 2.0 (c-abs (c* h0 (c* h1 h2))))))

(defn stage4-chebyshev-lpf-5th
  "第 8 集：5 阶 50Ω 切比雪夫低通滤波器 = 频域上的 (filter #(< freq 23MHz))"
  [sig]
  (let [z-src (:z-out sig)
        g20   (lpf-5th-gain-at 20e6 z-src 50.0)
        g40   (lpf-5th-gain-at 40e6 z-src 50.0)
        g60   (lpf-5th-gain-at 60e6 z-src 50.0)
        ;; 相对 20MHz 基波，计算滤波器对 40MHz / 60MHz 额外砍掉多少 dB
        att40 (to-db (/ g40 g20))
        att60 (to-db (/ g60 g20))
        h-old (:harmonics-dbc sig)
        h-new {20e6 0.0
               40e6 (+ (get h-old 40e6) att40)
               60e6 (+ (get h-old 60e6) att60)}]
    (-> sig
        (assoc :stage :stage4-lpf-5th
               :lpf-pass-loss-db (to-db g20)
               :lpf-att-40m-db att40
               :lpf-att-60m-db att60
               :vpp-open (* (:vpp-open sig) g20)
               :harmonics-dbc h-new))))

(defn calc-thd-percent [{:keys [harmonics-dbc]}]
  (let [p-harm (reduce + (for [[f dbc] harmonics-dbc :when (> f 20e6)]
                           (Math/pow 10.0 (/ dbc 10.0))))]
    (* 100.0 (Math/sqrt p-harm))))

(defn connect-sma-load
  "最后接上外部 50Ω 射频负载（SMA 同轴口），检测如果跳过前面隔离级会发生什么！"
  [sig r-load]
  (if (and (:min-safe-load-z sig) (< r-load (:min-safe-load-z sig)))
    (assoc sig
           :status :STALLED-OSCILLATION!
           :reason (format "负载 %.0fΩ 太重（低于最小安全阻抗 %.0fΩ），直接把前级振荡器拖停振！"
                           (double r-load) (double (:min-safe-load-z sig)))
           :vpp-on-load 0.0)
    (let [divider (/ r-load (+ (:z-out sig) r-load))
          vpp     (* (:vpp-open sig) divider)
          vrms    (/ vpp (* 2.0 (Math/sqrt 2.0)))
          p-mw    (* 1000.0 (/ (* vrms vrms) r-load))
          dbm     (* 10.0 (Math/log10 (max 1e-12 p-mw)))]
      (assoc sig
             :status :OK
             :r-load r-load
             :vpp-on-load vpp
             :power-dbm dbm
             :thd-percent (calc-thd-percent sig)))))

;; ============================================================================
;; 4. 主程序：运行完整流水线 + 对比“删掉任意一级会发生什么”（反事实实验）
;; ============================================================================
(defn run-full-pipeline [ct1-pf]
  (-> {:ct1-pf ct1-pf}
      stage1-colpitts-osc
      stage2-ce-buffer
      stage3-emitter-follower
      dc-block-and-50r-match
      stage4-chebyshev-lpf-5th
      (connect-sma-load 50.0)))

(defn -main []
  (println "==================================================================")
  (println "  Clojure 视角拆解 20MHz 50Ω 晶体振荡器（完整 39 元件信号流水线）")
  (println "==================================================================")

  (println "\n【1. 整机直流工作点（每颗三极管的局部 let 偏置状态）】")
  (doseq [[label cfg] [["Q1 (振荡核心)" {:ra 15e3 :rb 10e3 :re-dc 1.8e3 :rc 0.0}]
                       ["Q2 (共射缓冲)" {:ra 15e3 :rb 6.8e3 :re-dc 202.0 :rc 390.0}]
                       ["Q3 (射极跟随)" {:ra 4.7e3 :rb 4.7e3 :re-dc 120.0 :rc 0.0}]]]
    (let [{:keys [vb-v ve-v vc-v ie-ma]} (solve-bjt-dc cfg)]
      (printf "  %-14s -> Vb=%.2fV, Ve=%.2fV, Vc=%.2fV, Ie=%.2f mA%n"
              label vb-v ve-v vc-v ie-ma)))

  (println "\n【2. 完整 -> 流水线正常输出（CT1 = 39 pF 标称校准）】")
  (let [res (run-full-pipeline 39.0)]
    (printf "  频率: %.6f MHz (偏置 %+.1f ppm, CL_eff=%.2f pF)%n"
            (:freq-mhz res) (:pull-ppm res) (:cl-eff-pf res))
    (printf "  50Ω 输出: %.3f Vpp (%+.2f dBm) | 直流偏置=%.1fV | 源内阻=%.1fΩ%n"
            (:vpp-on-load res) (:power-dbm res) (:dc-offset-v res) (:z-out res))
    (printf "  5阶 LPF 滤波: 20MHz插损=%.2f dB | 40MHz额外砍 %.1f dB -> H2=%.1f dBc | 60MHz -> H3=%.1f dBc%n"
            (:lpf-pass-loss-db res) (:lpf-att-40m-db res)
            (get-in res [:harmonics-dbc 40e6]) (get-in res [:harmonics-dbc 60e6]))
    (printf "  最终波形纯度 THD: %.2f%% (超纯净正弦波！)%n" (:thd-percent res)))

  (println "\n【3. 反事实实验：如果偷懒删掉某一级会怎样？】")
  (let [exp-a (-> {:ct1-pf 39.0} stage1-colpitts-osc (connect-sma-load 50.0))
        exp-b (-> {:ct1-pf 39.0} stage1-colpitts-osc stage2-ce-buffer (connect-sma-load 50.0))
        exp-c (-> {:ct1-pf 39.0} stage1-colpitts-osc stage2-ce-buffer
                  stage3-emitter-follower dc-block-and-50r-match (connect-sma-load 50.0))]
    (printf "  实验A（删掉 Q2+Q3，50Ω 直接捅进 Q1）: %s -> %s%n" (:status exp-a) (:reason exp-a))
    (printf "  实验B（删掉 Q3，拿 390Ω 的 Q2 硬推 50Ω）: 电压暴跌至 %.3f Vpp (损失 88.6%%！还带 %.2fV 直流)%n"
            (:vpp-on-load exp-b) (:dc-offset-v exp-b))
    (printf "  实验C（删掉第 4 级 5 阶 LPF）: 虽有 %.2f Vpp，但 H2=%.1f dBc，失真 THD 高达 %.1f%%！(歪波形)%n"
            (:vpp-on-load exp-c) (get-in exp-c [:harmonics-dbc 40e6]) (:thd-percent exp-c)))

  (println "\n【4. 调音旋钮 CT1 (10~50 pF) 频率牵引扫描】")
  (doseq [ct [10.0 20.0 30.0 39.0 50.0]]
    (let [{:keys [cl-eff-pf pull-ppm freq-mhz]} (stage1-colpitts-osc {:ct1-pf ct})]
      (printf "  CT1=%4.1f pF -> 等效负载电容=%5.2f pF -> 频偏=%+6.1f ppm (%.6f MHz)%n"
              ct cl-eff-pf pull-ppm freq-mhz))))

(-main)
