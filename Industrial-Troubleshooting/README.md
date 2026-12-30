# Industrial Troubleshooting
### تشخیص ناهنجاری در تصاویر صنعتی با استفاده از ویژگی‌های عمیق

## ۱. معرفی پروژه

این پروژه با هدف پیاده‌سازی یک سیستم **Industrial Image Anomaly Detection** روی مجموعه‌داده‌ی **MVTec-AD** توسعه داده شده است.

هدف سیستم، شناسایی نمونه‌های غیرعادی در تصاویر صنعتی و تولید **Anomaly Map** برای نمایش نواحی مشکوک در تصویر است.

در این پیاده‌سازی، ابتدا ویژگی‌های تصویری با استفاده از یک شبکه‌ی ازپیش‌آموزش‌دیده استخراج می‌شوند. سپس مراحل پردازش ویژگی‌ها در سطح دسته‌بندی انجام شده و در نهایت برای هر Category یک مدل مستقل به نام **Detection Head** آموزش داده می‌شود.

پروژه شامل مراحل اصلی زیر است:

1. Feature Extraction
2. Category Anchor Construction (CAC)
3. Category Information Mining (CIM)
4. Local Feature Routing (LFR)
5. Detection Head Training
6. Anomaly Detection
7. Evaluation

---

## ۲. مقاله مرجع

این پروژه با هدف پیاده‌سازی یک روش پژوهشی در حوزه‌ی Industrial Image Anomaly Detection توسعه یافته است.

**اطلاعات دقیق مقاله، عنوان رسمی، نویسندگان و DOI هنوز در اطلاعات بررسی‌شده تأیید نشده‌اند.**

بنابراین مشخصات مقاله باید پس از تطبیق با نسخه‌ی اصلی آن در این بخش درج شوند.

---

## ۳. روش‌شناسی

### ۳.۱. Feature Extraction

در مرحله‌ی نخست، از شبکه‌ی **WideResNet50_2** به‌عنوان Feature Extractor استفاده شده است.

این شبکه وظیفه‌ی استخراج ویژگی‌های سطح بالا از تصاویر صنعتی را بر عهده دارد.

پیش‌پردازش تصاویر شامل موارد زیر است:

- Resize تصاویر به ابعاد `224 × 224`
- استفاده از ImageNet Mean و Standard Deviation برای Normalization
- استخراج ویژگی‌ها از لایه‌های مختلف شبکه

دو نوع ویژگی در این مرحله استخراج می‌شوند:

**Global Features**

ویژگی‌های سطح تصویر که برای توصیف کلی محتوای تصویر استفاده می‌شوند.

**Local Features**

ویژگی‌های مکانی استخراج‌شده از لایه‌های `layer2` و `layer3`.

ویژگی‌های Local پس از هم‌ترازسازی مکانی با یکدیگر ترکیب می‌شوند.

مشخصات Feature Map نهایی:

| مشخصه | مقدار |
|---|---:|
| Backbone | WideResNet50_2 |
| layer2 Channels | 512 |
| layer3 Channels | 1024 |
| Total Channels | 1536 |
| Feature Map Size | 28 × 28 |
| Feature Dimension per Patch | 1536 |

در نتیجه، برای هر تصویر یک Feature Map با ابعاد `1536 × 28 × 28` تولید می‌شود.

### ۳.۲. Category Anchor Construction (CAC)

در این مرحله، از ویژگی‌های استخراج‌شده برای ساخت Anchorهای مرتبط با هر Category استفاده می‌شود.

هدف این مرحله، ایجاد نمایش‌های مرجع برای ویژگی‌های هر دسته است.

خروجی‌های این مرحله در مسیر زیر ذخیره می‌شوند:

`categories/category_anchors/`

فایل‌های اصلی:

- `category_anchors.pt`
- `reference_set.pt`

در پیاده‌سازی فعلی، ۱۰ Anchor برای هر Category در نظر گرفته شده و ویژگی‌های Projected دارای ۱۲۸ بُعد هستند.

![توزیع Category Anchors](reports/figures/anchor_distribution.png)

### ۳.۳. Category Information Mining (CIM)

این مرحله در Notebook زیر پیاده‌سازی شده است:

`notebooks/CIM.ipynb`

CIM یکی از مراحل پردازش اطلاعات مرتبط با Category در خط لوله‌ی پروژه است.

خروجی‌ها و جزئیات دقیق محاسبات این مرحله باید بر اساس کد نهایی Notebook مستندسازی شوند.

### ۳.۴. Local Feature Routing (LFR)

این مرحله در Notebook زیر پیاده‌سازی شده است:

`notebooks/LFR.ipynb`

اطلاعات مربوط به Routing در مسیر زیر نگهداری می‌شوند:

`categories/routing/routing_index.pt`

همچنین اطلاعات Category Assignment برای هر دسته به‌صورت جداگانه ذخیره شده‌اند:

`categories/category_assignments/`

### ۳.۵. Detection Heads

در مرحله‌ی نهایی، برای هر یک از ۱۵ Category یک Detection Head مستقل آموزش داده می‌شود.

معماری ثبت‌شده برای Detection Head به شکل زیر است:

```text
Input: 1536
      |
Linear: 1536 → 1024
      |
ReLU
      |
Linear: 1024 → 1
      |
Anomaly Logit
```

این شبکه برای هر Spatial Patch یک مقدار خروجی تولید می‌کند.

سپس با استفاده از Sigmoid، مقادیر خروجی به Anomaly Score تبدیل می‌شوند.

خروجی‌های مکانی به ابعاد `28 × 28` بازآرایی شده و برای تولید Anomaly Map به اندازه‌ی تصویر اصلی Resize می‌شوند.

برای هر Category یک مدل جداگانه آموزش داده شده است.

فایل‌های مدل و Checkpointها در مسیر زیر قرار دارند:

`categories/detection_heads/`

ساختار ذخیره‌سازی هر Category شامل موارد زیر است:

- `final.pt`
- `last_checkpoint.pt`
- `completed.json`

---

## ۴. معماری کلی سیستم

جریان کلی پردازش در پروژه به شکل زیر است:

```text
             Input Image
                  |
                  v
          Image Preprocessing
                  |
                  v
          WideResNet50_2
                  |
          +-------+-------+
          |               |
          v               v
     Global Features  Local Features
                          |
                          v
                   Feature Processing
                          |
                          v
                Category Anchor Construction
                          |
                          v
                Category Information Mining
                          |
                          v
                  Local Feature Routing
                          |
                          v
                 Category Assignments
                          |
                          v
                Category Detection Head
                          |
                          v
                   Sigmoid Scores
                          |
                          v
                    Anomaly Map
                          |
                          v
                 Anomaly Detection
```

---

## ۵. مجموعه‌داده

برای آموزش و ارزیابی مدل از مجموعه‌داده‌ی **MVTec Anomaly Detection (MVTec-AD)** استفاده شده است.

این Dataset شامل ۱۵ دسته از اشیاء و سطوح صنعتی است.

دسته‌بندی‌ها:

| ردیف | Category |
|---:|---|
| 1 | bottle |
| 2 | cable |
| 3 | capsule |
| 4 | carpet |
| 5 | grid |
| 6 | hazelnut |
| 7 | leather |
| 8 | metal_nut |
| 9 | pill |
| 10 | screw |
| 11 | tile |
| 12 | toothbrush |
| 13 | transistor |
| 14 | wood |
| 15 | zipper |

ساختار Dataset شامل تصاویر Train، تصاویر Test و Ground Truth Maskهای مربوط به نواحی معیوب است.

![توزیع مجموعه‌داده](reports/figures/dataset_distribution.png)

### نمونه تصاویر Dataset

![نمونه تصاویر آزمایشی](reports/random_test_samples.png)

### نمونه تصاویر معیوب

![نمونه تصاویر دارای ناهنجاری](reports/random_anomaly_sample.png)

### Ground Truth

Ground Truth Maskها برای نمایش نواحی معیوب و بررسی مکانی ناهنجاری‌ها در Dataset موجود هستند.

![نمونه Ground Truth](reports/anomaly_ground_truth_samples.png)

هر Category علاوه بر تصاویر، فایل `normal_captions_index.json` دارد و کنار بیشتر تصاویر نیز فایل متنی هم‌نام (`.txt`) قرار گرفته است. نقش این فایل‌ها در خط لوله باید از روی کد مستند شود.

مجموعه‌ی Test در مجموع ۱۷۲۵ تصویر دارد: ۴۶۷ تصویر سالم و ۱۲۵۸ تصویر معیوب.

---

## ۶. خط لوله پیاده‌سازی

پیاده‌سازی پروژه در چند Notebook مستقل سازمان‌دهی شده است.

| Notebook | وظیفه |
|---|---|
| `feature_extraction.ipynb` | استخراج Global و Local Features |
| `CAC.ipynb` | ساخت Category Anchors |
| `CIM.ipynb` | پردازش Category Information |
| `LFR.ipynb` | اجرای Local Feature Routing |
| `Detection_Heads.ipynb` | آموزش Detection Heads |
| `Detection_Heads_Bottle_Benchmark.ipynb` | آزمایش و Benchmark دسته‌ی bottle |
| `main.ipynb` | Notebook اصلی پروژه |

ترتیب کلی مراحل اجرا:

1. آماده‌سازی Dataset
2. استخراج Featureها
3. ساخت Category Anchors
4. اجرای Category Information Mining
5. اجرای Local Feature Routing
6. آموزش Detection Heads
7. ارزیابی مدل‌ها

---

## ۷. نصب و وابستگی‌ها

ابتدا Repository را دریافت کنید:

```bash
git clone <repository-url>
cd Implementation
```

فایل‌های `__pycache__` پروژه نشان می‌دهند کد با **Python 3.11** اجرا شده است.

سپس محیط مجازی Python را ایجاد کنید:

```bash
python -m venv .venv
```

فعال‌سازی محیط در Windows:

```powershell
.venv\Scripts\Activate.ps1
```

نصب وابستگی‌ها:

```bash
pip install -r requirements.txt
```

Dataset باید در `Data/MVTec-AD/` و وزن Backbone در `weights/resnet/wide_resnet50_2.pth` قرار گیرد.

پس از آماده‌سازی Dataset و بررسی مسیر فایل‌ها، Notebookهای پروژه را اجرا کنید.

```bash
jupyter lab
```

**توجه:** نسخه‌های دقیق کتابخانه‌ها و تنظیمات محیط باید با محتوای نهایی `requirements.txt` و گزارش محیط پروژه تطبیق داده شوند.

---

## ۸. نحوه استفاده

پس از نصب، Notebookهای پوشه‌ی `notebooks/` به ترتیب زیر اجرا می‌شوند:

1. `feature_extraction.ipynb`
2. `CAC.ipynb`
3. `CIM.ipynb`
4. `LFR.ipynb`
5. `Detection_Heads.ipynb`

نقش دقیق `main.ipynb` و روش اجرای Inference روی تصویر جدید هنوز باید از روی کد مستند شود.

### نمونه خروجی Inference

![Inference Sample 1](reports/inference/20261229_213254_WIN_20260422_01_39_02_Pro.png)

![Inference Sample 2](reports/inference/20261229_213346_007.png)

![Inference Sample 3](reports/inference/20261229_213357_017.png)

![Inference Sample 4](reports/inference/20261229_213425_001.png)

---

## ۹. نتایج آزمایش‌ها

عملکرد مدل‌ها با استفاده از پنج معیار Image-level ارزیابی شده است:

| Metric | توضیح |
|---|---|
| Accuracy | نسبت پیش‌بینی‌های صحیح به کل نمونه‌ها |
| Precision | نسبت پیش‌بینی‌های مثبت صحیح به کل پیش‌بینی‌های مثبت |
| Recall | نسبت نمونه‌های مثبت شناسایی‌شده به کل نمونه‌های مثبت |
| F1-Score | میانگین هارمونیک Precision و Recall |
| ROC-AUC | توانایی مدل در تفکیک نمونه‌های Normal و Anomaly |

### ۹.۱. نتایج تفکیک‌شده بر اساس Category

| Category | Images | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| bottle | 83 | 0.7590 | 0.7590 | 1.0000 | 0.8630 | 0.7817 |
| cable | 150 | 0.6133 | 0.6133 | 1.0000 | 0.7603 | 0.9164 |
| capsule | 132 | 0.8788 | 0.8780 | 0.9908 | 0.9310 | 0.8197 |
| carpet | 117 | 0.8291 | 0.8165 | 1.0000 | 0.8990 | 0.9474 |
| grid | 78 | 0.7564 | 0.7714 | 0.9474 | 0.8504 | 0.8605 |
| hazelnut | 110 | 0.7000 | 0.6796 | 1.0000 | 0.8092 | 0.9954 |
| leather | 124 | 0.7823 | 0.7731 | 1.0000 | 0.8720 | 1.0000 |
| metal_nut | 115 | 0.8087 | 0.8087 | 1.0000 | 0.8942 | 0.9976 |
| pill | 167 | 0.8862 | 0.8961 | 0.9787 | 0.9356 | 0.9078 |
| screw | 160 | 0.7688 | 0.8596 | 0.8235 | 0.8412 | 0.7827 |
| tile | 117 | 0.7179 | 0.7179 | 1.0000 | 0.8358 | 0.9744 |
| toothbrush | 42 | 0.7143 | 0.7143 | 1.0000 | 0.8333 | 0.8000 |
| transistor | 100 | 0.4100 | 0.4040 | 1.0000 | 0.5755 | 0.9400 |
| wood | 79 | 0.8608 | 0.8451 | 1.0000 | 0.9160 | 0.9719 |
| zipper | 151 | 0.9073 | 0.9200 | 0.9664 | 0.9426 | 0.9120 |
| **میانگین ۱۵ دسته** | — | **0.7595** | **0.7638** | **0.9805** | **0.8506** | **0.9072** |

**نکته:** این جدول شامل معیارهای Image-level است و نباید به‌عنوان ارزیابی Pixel-level Localization در نظر گرفته شود.

### ۹.۲. تحلیل تصاویر سالم (False Positive)

Recall بالا به‌تنهایی نشانه‌ی عملکرد خوب نیست. با محاسبه از روی Precision، Recall و تعداد تصاویر هر دسته، از ۴۶۷ تصویر سالم فقط ۹۹ مورد درست تشخیص داده شده‌اند (**Specificity ≈ 21%**) و ۳۶۸ مورد به‌اشتباه معیوب اعلام شده‌اند.

| Category | تصاویر سالم | تشخیص درست | False Positive | False Negative |
|---|---:|---:|---:|---:|
| bottle | 20 | 0 | 20 | 0 |
| cable | 58 | 0 | 58 | 0 |
| capsule | 23 | 8 | 15 | 1 |
| carpet | 28 | 8 | 20 | 0 |
| grid | 21 | 5 | 16 | 3 |
| hazelnut | 40 | 7 | 33 | 0 |
| leather | 32 | 5 | 27 | 0 |
| metal_nut | 22 | 0 | 22 | 0 |
| pill | 26 | 10 | 16 | 3 |
| screw | 41 | 25 | 16 | 21 |
| tile | 33 | 0 | 33 | 0 |
| toothbrush | 12 | 0 | 12 | 0 |
| transistor | 60 | 1 | 59 | 0 |
| wood | 19 | 8 | 11 | 0 |
| zipper | 32 | 22 | 10 | 4 |

- در `bottle`، `cable`، `metal_nut`، `tile` و `toothbrush` همه‌ی تصاویر معیوب تشخیص داده شده‌اند؛ یعنی Accuracy این دسته‌ها فقط برابر نسبت تصاویر معیوب است.
- در چند دسته ROC-AUC بالاست ولی Accuracy پایین است (مثلاً `leather`: 1.0000 در برابر 0.7823 و `transistor`: 0.9400 در برابر 0.4100). این الگو نشان می‌دهد آستانه‌ی تصمیم (Threshold) مناسب تنظیم نشده است.
- روش انتخاب Threshold باید از روی کد مستند شود. تنظیم آن باید روی داده‌ی Validation جدا از Test انجام شود.

### ۹.۳. نمودار Accuracy

![Accuracy](reports/detection_heads_accuracy.png)

### ۹.۴. نمودار Precision

![Precision](reports/detection_heads_precision.png)

### ۹.۵. نمودار Recall

![Recall](reports/detection_heads_recall.png)

### ۹.۶. نمودار F1-Score

![F1 Score](reports/detection_heads_f1.png)

### ۹.۷. نمودار ROC-AUC

![ROC-AUC](reports/detection_heads_roc-auc.png)

### ۹.۸. روند آموزش Detection Heads

نمودار زیر روند Training Loss مدل‌های مربوط به Categoryهای مختلف را نمایش می‌دهد.

![Training Loss All Heads](reports/figures/training_loss_all_heads.png)

نمودار Learning Rate نیز در مسیر زیر موجود است:

`categories/detection_heads/learning_rate_all_heads.png`

### ۹.۹. فایل‌های نتایج و گزارش‌ها

خروجی‌های عددی و تصویری پروژه در پوشه‌ی `reports/` و همچنین فایل‌های CSV مربوط به ارزیابی نگهداری می‌شوند.

فایل‌های مهم:

| فایل | محتوا |
|---|---|
| `categories/evaluation_metrics.csv` | معیارهای ارزیابی |
| `categories/detection_heads/evaluation_results.csv` | نتایج Detection Heads |
| `reports/tables/anchor_inventory.csv` | اطلاعات Anchorها |
| `reports/tables/dataset_distribution.csv` | اطلاعات توزیع Dataset |
| `reports/tables/feature_inventory.csv` | اطلاعات Featureها |
| `reports/tables/training_summary.csv` | خلاصه آموزش |
| `reports/environment-check.txt` | اطلاعات محیط اجرا |
| `reports/installed-packages.txt` | کتابخانه‌های نصب‌شده |

---

## ۱۰. ساختار پروژه

ساختار اصلی پروژه به شکل زیر است:

```text
Implementation/
│
├── requirements.txt
│
├── Data/
│   ├── MVTec-AD.zip
│   └── MVTec-AD/
│
├── notebooks/
│   ├── main.ipynb
│   ├── feature_extraction.ipynb
│   ├── CAC.ipynb
│   ├── CIM.ipynb
│   ├── LFR.ipynb
│   ├── Detection_Heads.ipynb
│   └── Detection_Heads_Bottle_Benchmark.ipynb
│
├── src/
│   ├── dataset.py
│   ├── extract_features.py
│   ├── model.py
│   ├── preprocessing.py
│   └── utils.py
│
├── categories/
│   ├── evaluation_metrics.csv
│   ├── category_anchors/
│   ├── category_assignments/
│   ├── global_features/
│   ├── local_features/
│   ├── metadata/
│   ├── projected_features/
│   ├── routing/
│   └── detection_heads/
│
├── checkpoints/
│   └── bottle_detection_head_best.pt
│
├── weights/
│   ├── heads/
│   └── resnet/
│       └── wide_resnet50_2.pth
│
└── reports/
    ├── figures/
    ├── inference/
    ├── samples/
    ├── tables/
    ├── environment-check.txt
    ├── installed-packages.txt
    ├── README-preparation-report.txt
    ├── dataset_distribution.png
    ├── anomaly_ground_truth_samples.png
    ├── random_anomaly_sample.png
    ├── random_test_samples.png
    ├── detection_heads_accuracy.png
    ├── detection_heads_precision.png
    ├── detection_heads_recall.png
    ├── detection_heads_f1.png
    └── detection_heads_roc-auc.png
```

### توضیح پوشه‌ها

- `Data/`: مجموعه‌داده‌ی MVTec-AD
- `notebooks/`: مراحل آزمایش و پیاده‌سازی
- `src/`: ماژول‌های Python پروژه
- `categories/`: ویژگی‌ها، Anchorها، Routing و مدل‌های آموزش‌دیده
- `checkpoints/`: Checkpointهای منتخب
- `weights/`: وزن‌های شبکه‌ها
- `reports/`: نمودارها، جداول و خروجی‌های آزمایش

---

## ۱۱. محدودیت‌ها و مسیر توسعه آینده

1. اصلاح انتخاب Threshold برای کاهش False Positive (بخش ۹.۲)، به‌ویژه در `transistor`.
2. بهبود قدرت تفکیک در دسته‌هایی با ROC-AUC پایین‌تر: `bottle`، `screw`، `toothbrush` و `capsule`.
3. ارزیابی Anomaly Map با معیارهای Pixel-level مانند Pixel-AUROC و PRO، و مقایسه با Ground Truth Mask.
4. بررسی حساسیت عملکرد به Feature Extraction و تنظیمات Detection Head.
5. بررسی Generalization روی تصاویر صنعتی خارج از Dataset.
6. تکمیل فایل‌های متنی جاافتاده در `grid` و `wood` در صورت استفاده‌ی خط لوله از آن‌ها.
7. تکمیل مستندات CIM، LFR و مشخصات مقاله‌ی مرجع.

---

## ۱۲. مراجع

1. P. Bergmann, M. Fauser, D. Sattlegger, C. Steger, *MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection*, CVPR 2019. (مجوز Dataset: CC BY-NC-SA 4.0)
2. S. Zagoruyko, N. Komodakis, *Wide Residual Networks*, BMVC 2016.
3. مقاله‌ی اصلی روش: اطلاعات کتاب‌شناختی پس از تأیید نسخه‌ی مرجع تکمیل می‌شود.

---

## وضعیت مستندات

این README بر اساس ساختار فایل‌ها، گزارش آماده‌سازی پروژه، تنظیمات ثبت‌شده و نتایج ارزیابی موجود تهیه شده است. جزئیات دقیق برخی مراحل الگوریتمی، مشخصات مقاله و نسخه‌های وابستگی‌ها هنوز نیازمند تطبیق با کد و منابع اصلی هستند.
