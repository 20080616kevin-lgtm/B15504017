
1. 專題目的與功能

本專題使用 Python 建立簡化棒球飛行模型，分析重力、空氣阻力與球體旋轉（馬格努斯效應）對投球軌跡的影響。使用者可設定初始速度、投球角度、初始高度與旋轉速度，並比較三種模型：只有重力、重力加空氣阻力、重力加空氣阻力及旋轉效應。程式輸出軌跡圖、高度/速度圖及 CSV 數據。

2. 理論原理與方程式

座標定義：x 軸朝捕手、y 軸為側向、z 軸向上。狀態向量為 `s=(x,y,z,vx,vy,vz)`。

牛頓第二運動定律及運動學：

m * (dv/dt) = Fg + FD + FM
dr/dt = v

重力：

Fg = (0, 0, -mg)

二次空氣阻力：

FD = -1/2 * ρ * CD * A * |v| * v

簡化馬格努斯模型：

S = R * |ω| / |v|

CL = min(1.5 * S, 0.60)

FM = 1/2 * ρ * A * CL * |v|^2
     * (ω × v) / |ω × v|
若速度或旋轉為零，或兩向量平行，程式將馬格努斯力設為零。變數：m 為質量(kg)、g 為重力加速度(m/s²)、rho 為空氣密度(kg/m³)、CD 為阻力係數、A 為迎風面積(m²)、R 為球半徑(m)、omega 為角速度向量(rad/s)。此馬格努斯模型為教育用途的簡化近似，係數未經真實球路資料校準。



3. 安裝與使用

需求：Python 3.10+、NumPy、Matplotlib。


python -m pip install -r requirements.txt
python main.py --demo


自訂參數：

python main.py

依提示輸入初速(m/s)、投球角度(deg，向下為負)、初始高度(m)及旋轉速度(rpm)。按 Enter 使用預設值。



4. 執行成果展示與驗證

執行後觀察三種模型的側視與俯視軌跡，以及高度/速度隨時間變化。
輸入條件，直接按 Enter 使用預設值[]。
初始速度 (m/s) [40.0]: 
投球仰角 (deg；向下為負) [-2.0]: 
初始高度 (m) [1.8]: 
旋轉速度 (rpm) [1800.0]: 

Gravity only
  flight_time_s: 0.4800
  horizontal_displacement_m: 19.1896
  lateral_displacement_m: 0.0000
  maximum_height_m: 1.8000
  final_speed_m_s: 40.4389
  landing_x_m: 19.1896
  landing_y_m: 0.0000

Gravity + drag
  flight_time_s: 0.4934
  horizontal_displacement_m: 18.6230
  lateral_displacement_m: 0.0000
  maximum_height_m: 1.8000
  final_speed_m_s: 36.1369
  landing_x_m: 18.6230
  landing_y_m: 0.0000

Gravity + drag + spin
  flight_time_s: 0.7621
  horizontal_displacement_m: 28.0368
  lateral_displacement_m: 0.0000
  maximum_height_m: 1.8000
  final_speed_m_s: 34.1573
  landing_x_m: 28.0368
  landing_y_m: 0.0000

圖表與數據已儲存至：C:\Users\wolf6\Downloads\baseball_pitch_simulation_project_vscode\outputs
圖表視窗已開啟；查看完畢後關閉視窗即可結束程式。

5. 程式架構
 `physics.py`：  重力向量  重力  二次阻力  流體阻力近似  旋轉升力近似  馬格努斯效應 合力除以質量  牛頓第二定律 
 `simulation.py`：  建立狀態微分方程  dr/dt=v、dv/dt=a 單步數值積分  RK4 逐步積分至落地  初值問題求解 計算飛行時間、位移、最高點等  數據分析 
 `visualization.py`  繪圖  資料視覺化 
 `main.py`  參數輸入、模型比較、CSV 輸出  程式流程整合 
6. 參考資料

1. NASA Glenn Research Center https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/
2. NASA Glenn Research Center https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/baseball/
3. NumPy Documentation https://numpy.org/doc/
4. Matplotlib Documentation https://matplotlib.org/stable/


7. 模型限制

本模型將空氣密度與阻力係數視為常數，未考慮縫線方向、縫線造成的非對稱力、風場、球體姿態及旋轉軸隨時間改變。馬格努斯升力係數採用簡化假設，因此適合課堂物理趨勢分析，不應用於精準預測職業投球。
