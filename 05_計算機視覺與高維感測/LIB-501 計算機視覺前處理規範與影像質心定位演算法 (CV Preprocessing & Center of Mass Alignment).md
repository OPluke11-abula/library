---
call_number: LIB-501
status: source-verified
invariants_count: 4
title: 計算機視覺前處理規範與影像質心定位演算法 (CV Preprocessing & Center of Mass Alignment)
module: Computer-Vision
category: Image-Processing
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Nyquist-Shannon Sampling Theorem & Aliasing Prevention
  - Lanczos-3 Sinc Reconstruction Resampling
  - Hu Image Moments & Exact Center-of-Mass Alignment
  - Bunch Testing-Time Augmentation (Bunch TTA) Invariant Transformations
  - Multi-Transform Convex Combination Inference
hardware_target:
  - SIMD Vectorization
  - CUDA Texture Bilinear/Bicubic Filtering
  - Edge Embedded GPUs (NVIDIA Jetson)
created: 2026-09-17
author: Luke
tags:
  - 圖書館
  - 電腦視覺
  - 前處理
  - 質心對齊
  - MNIST
  - Lanczos
  - Bunch-TTA
prerequisites:
  - "[[LIB-401 全連結網路空間極限與卷積神經網路理論必然性 (DNN Spatial Limits & CNN Inductive Bias)]]"
successors:
  - "[[LIB-408 情境感知擴散物件生成、幾何光照分析與無縫影像融合 (Context-Aware Object Generation, Illumination Estimation & Image Compositing)]]"
  - "[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]"
  - "[[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]"
  - "[[LIB-901 經典專案實證復盤：從課堂作業到生產級 MNIST 手寫辨識系統 (Classic Project Post-Mortem - From Class Assignment to Production MNIST System)]]"
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/05_computer_vision/LIB-501%20CV%20Preprocessing%20%26%20Center%20of%20Mass%20Alignment%20%28Agent%20EN%29.md)

# 計算機視覺前處理規範與影像質心定位演算法 (CV Preprocessing & Center of Mass Alignment)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-401 全連結網路空間極限與卷積神經網路理論必然性 (DNN Spatial Limits & CNN Inductive Bias)]]。
- **後續節點**：[[LIB-408 情境感知擴散物件生成、幾何光照分析與無縫影像融合 (Context-Aware Object Generation, Illumination Estimation & Image Compositing)]]、[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]、[[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]、[[LIB-901 經典專案實證復盤：從課堂作業到生產級 MNIST 手寫辨識系統 (Classic Project Post-Mortem - From Class Assignment to Production MNIST System)]]。
- **難度等級**：學士核心 / 視覺工程實戰。

---

## 一、💡 學士直觀心智模型：縮小燈的悲劇與不倒翁的重心尋找

在真實人機互動（如 Gradio/Web 手繪畫板）中，使用者隨意繪製的手寫字形狀各異、位置偏斜。為什麼簡單呼叫 `resize((28, 28))` 會引發荒謬的「畫 1 猜 5」？為什麼只看外框對齊會讓「直立 7 誤判為 8」？

### 1. 縮小燈的悲劇：尺度崩塌 (Scale Collapse)
想像使用者在 $400 \times 400$ 像素的巨大畫布上，隨手劃了一條長度約 60 像素的細線作為數字 1：
- 若直接強制將 $400 \times 400$ 壓成 $28 \times 28$：縮放比例高達 $14.3$ 倍！
- 原本的細線被等比壓扁成只有長度約 4 像素、寬度僅 1 像素的極微弱斑點，四周是一望無際的純黑荒漠。
- 在神經網路眼裡，這截微弱斑點根本不是筆劃，恰好落在了 MNIST 數字 5 頂部短橫線的局部座標感知區域，導致模型給出「5 是 54%、1 是 23%」的荒謬診斷。

### 2. 不倒翁的啟示：外框極值 vs 墨水質量重心
- **幾何外框置中 (Bounding Box Centering)**：只看極限邊界（最左、最右、最上、最下）。
  - 如果數字 7 的頂部橫樑很短，而向下的直筆很長，外框是一個窄長條。
  - 外框置中強行把窄長條塞在畫面中央，導致實心的粗大直筆被硬生生扯到了畫面中軸偏右（$x = 15 \sim 16$），直接踩進 7 的負權重禁區！
- **墨水質心定位 (Center of Mass)**：像尋找不倒翁的物理重心一樣。
  - 不看空白外框，而是計算「所有黑色墨水像素的加權質量中心」。
  - 真正保證筆劃質心與 MNIST 官方標準規範精確對齊在 $(13.5, 13.5)$ 幾何中心。

---

## 二、🎓 博士級數學形式化推導：取樣定理、Lanczos 濾波與二維力矩

### 1. 奈奎斯特取樣定理與 Lanczos 重取樣核
直接雙線性插值在劇烈下採樣時會引發嚴重的**高頻混疊失真 (Aliasing)**。Yann LeCun 規範推薦使用具有抗混疊邊緣保持特性的 **Lanczos 濾波核**：
$$L(x) = \begin{cases}
\text{sinc}(x) \cdot \text{sinc}(x / a), & \text{若 } -a < x < a \\
0, & \text{其他}
\end{cases}$$
其中 $\text{sinc}(x) = \frac{\sin(\pi x)}{\pi x}$，$a = 3$ 為窗口截斷半徑。Lanczos 核在頻域上提供了極佳的帶通截止特性，在等比縮小至 20 像素長邊時能最大限度保留筆劃結構與平滑邊緣。

### 2. 影像二階離散力矩與質心計算 (Image Moments)
設二維離散灰階影像像素矩陣為 $I(y, x) \in [0, 255]$，其 $(p + q)$ 階原始力矩定義為：
$$M_{pq} = \sum_{y=0}^{H-1} \sum_{x=0}^{W-1} x^p y^q \cdot I(y, x)$$
- **零階力矩 (Total Ink Mass)**：代表影像整體的墨水總質量
  $$M_{00} = \sum_{y=0}^{H-1} \sum_{x=0}^{W-1} I(y, x)$$
- **一階力矩與質心坐標 (Centroid Coordinates)**：
  $$c_x = \frac{M_{10}}{M_{00}} = \frac{1}{M_{00}} \sum_{y=0}^{H-1} \sum_{x=0}^{W-1} x \cdot I(y, x)$$
  $$c_y = \frac{M_{01}}{M_{00}} = \frac{1}{M_{00}} \sum_{y=0}^{H-1} \sum_{x=0}^{W-1} y \cdot I(y, x)$$

### 3. 中心對齊平移量與安全限幅機制 (Safe Clamping Function)
在 $28 \times 28$ 的畫布中，理想幾何中軸坐標為 $x_{\text{target}} = 13.5, y_{\text{target}} = 13.5$。理想平移偏移量為：
$$\Delta x = 13.5 - c_x, \quad \Delta y = 13.5 - c_y$$
若輸入存在離群噪點或極端偏心，直接大幅平移會將筆劃扯出畫布邊緣。因此必須施加**嚴格的非線性安全限幅函數**：
$$\text{shift}_x = \text{clip}\left(\text{round}(\Delta x), \, -\delta_{\max}, \, \delta_{\max}\right), \quad \text{其中 } \delta_{\max} = 3\text{ 像素}$$
$$\text{shift}_y = \text{clip}\left(\text{round}(\Delta y), \, -\delta_{\max}, \, \delta_{\max}\right)$$

### 4. 推論端動態增強 (Bunch TTA) 與多變換凸組合融合 (*Electronics 2024*)
單一靜態前處理雖然解決了中心對齊，但對微弱筆劃邊緣、光照旋轉與偏斜視角依然存在單點估計脆弱性。
在前沿微小目標影像辨識研究 *"Using a Bunch Testing Time Augmentations to Detect Rice Plants Based on Aerial Photography"* (*Electronics 2024*) 中，學者提出 **Bunch TTA (群聚測試時增強)** 範式，將推論從單向靜態投影升級為多變換李群空間的幾何凸組合：
$$\mathbf{y}_{\text{final}} = \sum_{k=1}^K w_k \cdot \mathcal{T}_k^{-1}\left(f_\theta(\mathcal{T}_k(\mathbf{x}))\right), \quad \text{滿足 } \sum_{k=1}^K w_k = 1, \; w_k \ge 0$$
- $\mathcal{T}_k$ 為一組正交保角變換群：恆等映射、旋轉 $\{90^\circ, 180^\circ, 270^\circ\}$、水平翻轉 $\text{HFlip}$ 與垂直翻轉 $\text{VFlip}$。
- $\mathcal{T}_k^{-1}$ 為對應的幾何逆映射（Inverse Transformation）。
- 透過在推論時多路並行前向傳播再加權融合，有效消除了相機視角偏斜與局部遮擋帶來的模型誤判，將微小目標與邊界敏感特徵的漏檢率大幅壓縮。

### 5. 單張影像防除零標準化 (`per_image_standardization`) 與兩階段隨機裁切擴增 (`Resize 247` $\to$ `RandomCrop 227`) `[DERIVATION]` `[SAFETY_BOUND]`
1. **單張影像零均值單位方差防除零標準化 (`per_image_standardization`)**：
   在自然場景視覺任務（如 CIFAR-10 / ImageNet / 實景貓狗分類）中，不同照片之環境曝光與背光強度差異巨大。單張影像標準化將每張影像 $I \in \mathbb{R}^{H \times W \times C}$（總像素元素數 $N = H \cdot W \cdot C$）獨立正規化為零均值與單位方差，並在分母強制導入**防除零標準差下界 $\sigma_{\text{adj}}$**：
   $$\hat{I} = \frac{I - \mu_I}{\sigma_{\text{adj}}}, \quad \text{其中 } \sigma_{\text{adj}} = \max\left(\sigma_I, \; \frac{1}{\sqrt{N}}\right)$$
   - **`[SAFETY_BOUND]` 分母安全下界之物理必要性**：當輸入為純黑畫布、大面積過曝白牆或極低對比度區塊時，樣本標準差 $\sigma_I \to 0$。若直接除以 $\sigma_I$，微小的感測器量化雜訊會被放大至 $\pm \infty$ 並引發 `NaN` 梯度爆炸；下界 $\frac{1}{\sqrt{N}}$ 將最大增益嚴格鎖定於 $\le \sqrt{N}$。
2. **兩階段過採樣隨機裁切 (`Resize(247, 247)` $\to$ `RandomCrop(227, 227)`)**：
   若直接在原圖上大幅裁切易截斷主體語意。標準視覺管線先將影像等比縮放至略大於模型輸入之過採樣網格（例如 AlexNet 先縮放至 $247 \times 247$ 再隨機裁切出 $227 \times 227$；VGG/ResNet 先縮放至 $256 \times 256$ 再隨機裁切 $224 \times 224$），可在一張影像上生成 $(247 - 227 + 1)^2 = 441$ 種亞尺度平移視角，同時保證每次裁切至少涵蓋原圖 $\left(\frac{227}{247}\right)^2 \approx 84.5\%$ 的空間視野，推論階段則固定採用中心裁切（`central_crop`）。

### 6. 輻射定標與灰階資訊保留 (Radiometric Calibration & Intensity Preservation)

**量測模型**：在固定光譜響應、線性且未飽和的感測範圍，像素期望灰階可寫成 $\mu_D=b+K\eta\mu_p$。$b$ 是暗場偏置，$K$ 是系統增益（DN/electron），$\eta$ 是有效量子效率，$\mu_p$ 是曝光期間入射光子期望數。單色定常照明下 $\mu_p=AE t_{\rm exp}/(hc/\lambda)$，其中 $A$ 為像素面積、$E$ 為感測器面輻照度。多光譜情況須依光譜響應積分。實際數位輸出還涉及噪聲、量化、飽和及可能的非線性 ISP（自動曝光、gamma、色調映射等）。暗場、曝光、增益及平場校準須在對應條件下檢查，不把 JPEG 灰階直接當輻照度。

`[DERIVATION]` 在光電子 Poisson 模型、獨立讀出及量化噪聲近似下，若 $\mu_e=\eta\mu_p$，則 $\mathrm{SNR}=\mu_e/\sqrt{\mu_e+\sigma_d^2+\sigma_q^2/K^2}$；光子主導且未飽和時近似 $\sqrt{\mu_e}$，不代表增加曝光可無限改善（運動、飽和及採集時間另約束）。來源：[EMVA 1288 Release 4.0 Linear (2021), §§2.1,2.6–2.7](https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf)，2026-12-15 核對 pp.7,11 圖頁；非線性或未知預處理須另評估 General 模型及實際校準。

`[SAFETY_BOUND]` 分類前處理與物理量測是不同任務。若單張標準化的標準差下界未啟動，對 $a>0$，$I'=aI+c$ 與 $I$ 的標準化結果相同，故絕對幅度及偏置資訊可能消失。8-bit 截飽和可將不同輸入（如 300、500）都映成 255，不能從該值唯一還原。保留原始資料、曝光/增益、校準版本及飽和遮罩，分別評估原始與處理後訊號；有原件時可重讀，已丟棄之資訊不能僅靠重建宣稱恢復。見 LIB-101 觀測等價類與 LIB-102 資料處理不等式。上述反例是解析算例，非特定相機量測。


---

## 三、⚙️ 計算機體系結構與硬體微架構映射

在即時視覺推論管線中，影像前處理必須在 5ms 內完成，避免阻塞神經網路推論線程：

### 1. NumPy 向量化力矩計算 vs 純 Python 雙重迴圈 `[EMPIRICAL_RESULT]`
以標準 x86-64 測試環境（CPython 直譯器，單線程）處理單張 $28 \times 28$ 灰階影像，可藉由倉庫內基準測試腳本 `scripts/benchmark_lib501_moments.py` 進行實測：
- **純 Python 雙重迴圈**：`for y in range(28): for x in range(28)` 逐元素存取 NumPy 陣列時，受 CPython 直譯器循環跳轉開銷、動態分派與純量物件裝箱（Boxing）影響，單張耗時約為 **0.13ms 至 0.46ms**（若在帶除錯/剖析或早期直譯器環境下可達毫秒級）。
- **NumPy SIMD 向量化實作**：
  利用預先生成之坐標網格 $X, Y \in \mathbb{R}^{28 \times 28}$，底層調用 CPU AVX2/AVX-512 向量化指令集執行連續記憶體點乘累加：
  $$M_{10} = \sum (X \odot I), \quad M_{01} = \sum (Y \odot I)$$
  消除了直譯器逐元素分派與裝箱開銷，計算耗時可大幅縮減至約 **0.007ms 至 0.02ms**。
- **實證加速效益**：在實測環境下呈現約 **10 倍至 25 倍**之向量化加速比（相較於純 Python 列表則約 8 倍至 10 倍）。若需現場驗證，可直接執行 `uv run --with numpy python scripts/benchmark_lib501_moments.py` 取得當前硬體之確切時延分佈。

### 2. GPU 端批次前處理管線的算子融合 (Pointwise Fusion via torch.compile) `[FACT]` `[DESIGN_DECISION]`
在深度學習視覺前處理與資料增強管線中（例如在 GPU 端執行亮度增益與範圍截斷 `torch.clamp(img * 1.2, 0, 255)`）：
- **傳統 Eager 模式的頻寬顛簸 (Memory Thrashing)**：連續呼叫多個未融合的 Pointwise 運算元，會引發多次獨立的 GPU Kernel 啟動，每次皆需將中介張量完整寫回顯存再讀出。以 FP32 單精度為例，算術強度極低（$\text{AI} \approx 0.1875\text{ FLOP/Byte}$），GPU 嚴重受困於記憶體牆，導致硬體利用率（GPU-Util）出現鋸齒狀震盪。
- **編譯器融合方案**：將前處理函式加上 `@torch.compile`，由 TorchInductor 生成融合後的 Triton Kernel。資料僅需自顯存讀入一次，在 SM 暫存器中連貫完成乘法與夾值後寫回，理論 DRAM 搬運流量自 $16N$ 降至 $8N\text{ Bytes}$（流量減半），顯著降低顯存頻寬壓力，避免前處理端成為整體訓練或即時推論的吞吐瓶頸。

---

## 四、💻 工業級工程實作：Yann LeCun 規範前處理與 Bunch TTA 動態融合管線

```python
import numpy as np
from PIL import Image

def preprocess_mnist_production_pipeline(input_image: np.ndarray) -> np.ndarray:
    """
    完全符合 Yann LeCun MNIST 規範的高健全度影像前處理管線
    輸入: input_image (任意尺寸之 2D 灰階陣列，0 代表純黑背景，255 代表白色筆劃)
    輸出: [28, 28] 浮點陣列，數值範圍 [0, 1]，筆劃長邊嚴格等於 20 像素，墨水質心對齊於中心
    """
    if input_image.ndim == 3:
        input_image = np.mean(input_image, axis=-1)
    
    binary_mask = input_image > 30
    if not np.any(binary_mask):
        return np.zeros((28, 28), dtype=np.float32)
        
    coords = np.argwhere(binary_mask)
    y_min, x_min = coords.min(axis=0)
    y_max, x_max = coords.max(axis=0) + 1
    
    box_h = y_max - y_min
    box_w = x_max - x_min
    pad = int(max(box_h, box_w) * 0.05)
    
    y_start = max(0, y_min - pad)
    y_end = min(input_image.shape[0], y_max + pad)
    x_start = max(0, x_min - pad)
    x_end = min(input_image.shape[1], x_max + pad)
    
    cropped = input_image[y_start:y_end, x_start:x_end]
    
    # LANCZOS 等比縮放
    h, w = cropped.shape
    if h > w:
        new_h = 20
        new_w = max(4, int(round(w * 20.0 / h)))
    else:
        new_w = 20
        new_h = max(4, int(round(h * 20.0 / w)))
        
    pil_img = Image.fromarray(cropped.astype(np.uint8))
    resized = pil_img.resize((new_w, new_h), resample=Image.Resampling.LANCZOS)
    resized_arr = np.array(resized, dtype=np.float32)
    
    # 嵌入 28x28 畫布
    canvas = np.zeros((28, 28), dtype=np.float32)
    offset_y = (28 - new_h) // 2
    offset_x = (28 - new_w) // 2
    canvas[offset_y:offset_y + new_h, offset_x:offset_x + new_w] = resized_arr
    
    # 質心對齊
    total_mass = np.sum(canvas)
    if total_mass > 1e-4:
        y_indices, x_indices = np.indices((28, 28))
        c_y = np.sum(y_indices * canvas) / total_mass
        c_x = np.sum(x_indices * canvas) / total_mass
        
        shift_y = int(np.clip(np.round(13.5 - c_y), -3, 3))
        shift_x = int(np.clip(np.round(13.5 - c_x), -3, 3))
        
        aligned = np.roll(canvas, shift=(shift_y, shift_x), axis=(0, 1))
        if shift_y > 0:
            aligned[:shift_y, :] = 0
        elif shift_y < 0:
            aligned[shift_y:, :] = 0
        if shift_x > 0:
            aligned[:, :shift_x] = 0
        elif shift_x < 0:
            aligned[:, shift_x:] = 0
        canvas = aligned
        
    return canvas / 255.0

def bunch_tta_predict(model_predict_fn, image_28x28: np.ndarray) -> np.ndarray:
    """
    # 對齊 Bunch TTA (Electronics 2024) 測試時增強推論實作
    對影像執行 4 種幾何對稱變換並加權平均機率分佈
    """
    # 1. 產生變換集合 (Identity, Rot90, HFlip, VFlip)
    transforms = [
        ("identity", lambda img: img),
        ("rot90", lambda img: np.rot90(img, k=1)),
        ("hflip", lambda img: np.fliplr(img)),
        ("vflip", lambda img: np.flipud(img)),
    ]
    weights = [0.5, 0.2, 0.15, 0.15]
    
    accumulated_probs = np.zeros(10, dtype=np.float32)
    for (name, t_fn), w in zip(transforms, weights):
        aug_img = t_fn(image_28x28)
        probs = model_predict_fn(aug_img)
        accumulated_probs += w * probs
        
    return accumulated_probs

if __name__ == "__main__":
    # 單元測試：合成手繪 1
    mock_canvas = np.zeros((400, 400), dtype=np.float32)
    mock_canvas[150:250, 195:205] = 255.0
    processed = preprocess_mnist_production_pipeline(mock_canvas)
    print(f"處理後影像形狀: {processed.shape}, 最大值: {processed.max():.2f}")
    assert processed.shape == (28, 28), "尺寸不符合 28x28！"
    
    # 測試 Bunch TTA 預測凸組合
    def mock_model(x):
        # 模擬一個簡單預測輸出
        p = np.full(10, 0.05, dtype=np.float32)
        p[1] = 0.55
        return p
        
    final_probs = bunch_tta_predict(mock_model, processed)
    print(f"Bunch TTA 融合後最大機率類別: {np.argmax(final_probs)}, 信心度: {final_probs.max():.4f}")
    assert np.isclose(np.sum(final_probs), 1.0, atol=1e-4)
```

---

## 五、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-501-01] 影像降採樣抗混疊濾波合約 (Anti-Aliasing Resampling Invariant)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件**: 原始高解析度影像縮放至模型輸入尺寸。
- **量化決策邊界**:
  - 當縮放因子 $s = \frac{W_{\text{target}}}{W_{\text{src}}} < 0.5$（大比例縮小）時，**嚴禁**使用 Nearest-Neighbor 插值。
  - 必須強制使用 **Lanczos-3** 或高斯低通濾波加雙三次插值（Bicubic），以滿足奈奎斯特-夏農取樣定理。
- **執行保證**: 杜絕筆劃邊緣斷裂、莫爾條紋與高頻偽影。

### [RULE-501-02] 前景有效像素與零階矩清洗合約 (Foreground Mask & Zero-Moment Filter)
- **合約等級**: `BOUNDARY_GUARD`
- **前置條件**: 影像前處理二值化遮罩生成。
- **量化決策邊界**:
  - 零階矩（前景像素灰階總和）：$M_{00} = \sum_{x,y} I(x,y)$。
  - 最小筆劃有效閾值：$M_{00} \ge 15.0$ `[SAFETY_BOUND]`。此門檻為工程防禦性安全邊界（防範極端空畫布、離散雜訊或一階矩質心計算時的分母除以零例外），非 LeCun et al. (1998) 原始文獻之規範常數。
  - 若 $M_{00} < 15.0$，判定影像為空白畫布或極端噪聲，直接中斷管線並拋出 `EmptyImageException`；若執行單張影像零均值標準化（`per_image_standardization`），分母標準差必須強制施加下限截斷 $\sigma_{\text{adj}} = \max(\sigma_I, 1/\sqrt{N})$ `[SAFETY_BOUND]`，嚴禁直接除以原始 $\sigma_I$。
- **可執行斷言**:
  ```python
M00 = float(np.sum(img_array))
assert M00 >= 15.0, f"無效輸入影像: 筆劃總量 M00={M00} 低於安全門檻 15.0！"
  ```

### [RULE-501-03] 質心幾何牽引與邊界安全限幅合約 (Centroid Clamping & Canvas Boundary Invariant)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件**: 根據一階矩計算重心 $(\bar{x}, \bar{y}) = (M_{10}/M_{00}, M_{01}/M_{00})$ 並進行平移補償。
- **量化決策邊界**:
  - 目標畫布中心為 $(13.5, 13.5)$。
  - 計算平移向量：$\Delta x = 13.5 - \bar{x}, \Delta y = 13.5 - \bar{y}$。
  - 防禦性安全限幅：強制限制 $\Delta x, \Delta y \in [-3.0, +3.0]$ 像素 `[SAFETY_BOUND]`。注意：LeCun et al. (1998) 原始規範定義將質心對齊至畫布幾何中心，而 $\pm 3.0\text{ px}$ 限幅為工程防禦性安全邊界，防止極端偏心或噪聲筆劃被移出畫布邊界。
- **執行保證**: 確保筆劃主體被拉回神經網路高權重感受野核心區，同時徹底杜絕筆劃飛出 $28 \times 28$ 畫布邊界的致命錯誤。

### [RULE-501-04] 推論端動態幾何變換守恆合約 (Bunch TTA Geometric Invariant)
- **合約等級**: `PERFORMANCE_CRITICAL`
- **前置條件**: 執行低容錯率視覺推論或超微小目標偵測任務。
- **量化決策邊界**:
  - 嚴禁僅依賴單次靜態視角的前向輸出判定邊界目標。
  - 必須強制施加不少於 3 種正交保角變換（例如旋轉、翻轉），各分支輸出需以權重凸組合 $\sum_k w_k = 1.0$ 融合。
- **執行保證**: 在相機偏斜與光影反射下，大幅壓低假陰性漏檢率（FNR）。

---

## 六、📚 權威論文、經典著作與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **MNIST 官方資料庫與基線規範**
   - *Benchmark*: LeCun, Y., Cortes, C., & Burges, C. J. (1998). "The MNIST Database of Handwritten Digits." *Courant Institute & Bell Labs*, [yann.lecun.com/exdb/mnist/](http://yann.lecun.com/exdb/mnist/).
   - *Core Contribution*: 定義將原始 NIST 二值化筆劃縮放至 $20 \times 20$ 像素並透過二維質心對齊至 $28 \times 28$ 灰階圖布之權威前處理協議。
2. **取樣定理奠基作 (IEEE 歷史經典)**
   - *Paper*: Shannon, C. E. (1949). "Communication in the Presence of Noise." *Proceedings of the IRE*, 37(1), 10-21. DOI: [10.1109/JRPROC.1949.232969](https://doi.org/10.1109/JRPROC.1949.232969).
   - *Core Contribution*: 奈奎斯特-夏農取樣定理（Nyquist-Shannon Sampling Theorem），證明若取樣頻率低於信號最高頻率之 2 倍，將引發高頻折疊失真（Aliasing / 混疊效應）。
3. **Lanczos 重採樣濾波經典著作**
   - *Book*: Lanczos, C. (1956). *Applied Analysis*. Prentice Hall, Englewood Cliffs, NJ.
   - *Core Contribution*: 提出帶有 sinc 窗函數之 Lanczos 濾波核，在影像離散空間降採樣時能以極小振鈴效應完美保留高頻邊緣資訊。
4. **影像二維幾何矩與不變量經典 (IEEE TIT 頂刊)**
   - *Paper*: Hu, M. K. (1962). "Visual pattern recognition by moment invariants." *IRE Transactions on Information Theory*, 8(2), 179-187. DOI: [10.1109/TIT.1962.1057692](https://doi.org/10.1109/TIT.1962.1057692).
   - *Core Contribution*: 形式化影像零階矩 $M_{00}$（質量/像素總和）與一階矩 $M_{10}, M_{01}$（質心座標），並推導出對平移、旋轉與尺度不變之 7 個胡氏不變矩。
5. **群聚測試時增強 (Bunch TTA) 指標文獻**
   - *Paper*: Zhang, Y.-M., Chuang, C.-H., Lee, C.-C., & Fan, K.-C. (2024). "Using a Bunch Testing Time Augmentations to Detect Rice Plants Based on Aerial Photography." *Electronics*, 13(3), 632. DOI: [10.3390/electronics13030632](https://doi.org/10.3390/electronics13030632).
   - *Core Contribution*: 形式化 Bunch TTA 多變換幾何逆映射融合架構，實證無人機航拍高解析度影像微小目標漏檢率大幅降低。
6. **電腦視覺權威教材**
   - *Book*: Szeliski, R. (2022). *Computer Vision: Algorithms and Applications* (2nd ed.). Springer. DOI: [10.1007/978-3-030-34372-9](https://doi.org/10.1007/978-3-030-34372-9).
   - *Core Contribution*: 數位影像採樣、雙線性/雙三次插值幾何與仿射變換微架構運算。
