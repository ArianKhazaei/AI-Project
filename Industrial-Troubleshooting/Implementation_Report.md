# Industrial Troubleshooting
### پیاده‌سازی سیستم تشخیص ناهنجاری تصاویر صنعتی

## معرفی پروژه

هدف این پروژه، پیاده‌سازی یک سیستم **Industrial Image Anomaly Detection** بر اساس روش مقاله‌ی مرجع و مجموعه‌داده‌ی **MVTec-AD** است.

سیستم با استفاده از ویژگی‌های استخراج‌شده از تصاویر، برای هر یک از ۱۵ دسته‌ی صنعتی یک Detection Head مستقل آموزش می‌دهد و در مرحله‌ی Inference ناهنجاری‌ها را شناسایی می‌کند.

## مسیر پیاده‌سازی

### ۱. راه‌اندازی محیط

در ابتدا محیط اجرای پروژه آماده شد:

- ایجاد ساختار پوشه‌ها و فایل‌های موردنیاز پروژه
- دانلود و آماده‌سازی Dataset مجموعه‌داده‌ی MVTec-AD
- دانلود وزن‌های pretrained مدل WideResNet50_2
- تنظیم محیط Python و وابستگی‌های موردنیاز
- آماده‌سازی مسیرهای ذخیره‌سازی Featureها و خروجی مراحل مختلف

### ۲. Feature Extraction

استخراج ویژگی‌ها با استفاده از WideResNet50_2 انجام شد.

**Global Feature Extraction**

استخراج Global Features از شبکه و ذخیره‌ی ویژگی‌های سطح تصویر.

Notebook: `feature_extraction.ipynb`

**Local Feature Extraction**

استخراج Local Features از لایه‌های `layer2` و `layer3`، هم‌ترازسازی مکانی و ترکیب آن‌ها برای ساخت Feature Map محلی.

Notebook: `feature_extraction.ipynb`

**Random Matrix Construction**

ساخت Random Projection Matrix برای کاهش بُعد ویژگی‌های Global.

Notebook: `feature_extraction.ipynb`

**Global Feature Dimensionality Reduction**

اعمال Random Projection برای کاهش ابعاد Global Features به ۱۲۸ و ذخیره‌ی خروجی کاهش‌یافته.

Notebook: `feature_extraction.ipynb`

### ۳. Category Anchor Construction (CAC)

هدف این مرحله، ساخت Anchorهای مرجع برای هر یک از ۱۵ Category بود.

مراحل اجرا:

1. انتخاب ۱۰ نمونه از هر یک از ۱۵ کلاس.
2. تشکیل `Reference Set` از نمونه‌های انتخاب‌شده.
3. استفاده از **Ward Linkage** برای خوشه‌بندی ویژگی‌ها.
4. استخراج Anchorهای هر Category.
5. ذخیره‌سازی Anchorهای تولیدشده برای مراحل بعدی.

خروجی‌های اصلی در مسیر زیر ذخیره شدند:

`categories/category_anchors/`

Notebook: `CAC.ipynb`

![Category Anchor Distribution](reports/figures/anchor_distribution.png)

### ۴. Category Information Mining (CIM)

در این مرحله، اطلاعات موردنیاز از کل Dataset پردازش و ذخیره شد تا در مرحله‌ی Routing مورد استفاده قرار گیرد.

Notebook: `CIM.ipynb`

### ۵. Local Feature Routing (LFR)

در این مرحله، Local Features هر تصویر بر اساس Category مربوط به آن به مسیر و Head اختصاصی خودش هدایت شدند.

مراحل اجرا:

1. پردازش Local Features تصاویر.
2. تعیین Category مربوط به هر تصویر.
3. اختصاص ویژگی‌ها به Detection Head همان Category.
4. ذخیره‌سازی اطلاعات Routing برای استفاده در آموزش.

خروجی‌ها در مسیر زیر ذخیره شدند:

`categories/routing/`

Notebook: `LFR.ipynb`

### ۶. آموزش Detection Heads

برای هر یک از ۱۵ Category یک Detection Head مستقل آموزش داده شد.

#### ۶.۱. Benchmark و انتخاب Batch Size

به دلیل محدودیت حافظه‌ی سخت‌افزاری، ابتدا آزمایش‌های مختلفی روی Category `bottle` انجام شد تا Batch Size مناسب مشخص شود.

Notebook: `Detection_Heads_Bottle_Benchmark.ipynb`

در این مرحله، آزمایش‌های مختلف با هدف پیدا کردن Batch Size مناسب و جلوگیری از مصرف بیش‌ازحد حافظه انجام شدند.

**Batch Size انتخاب‌شده: 32768**

#### ۶.۲. مدیریت حافظه

برای سازگاری فرایند آموزش با محدودیت منابع سیستم، الگوریتم مدیریت حافظه پیاده‌سازی شد.

هدف، کنترل مصرف RAM و VRAM و امکان پردازش Batchهای بزرگ بدون نیاز به بارگذاری یک‌باره‌ی تمام داده‌ها در حافظه بود.

#### ۶.۳. معماری Detection Head

برای هر Category یک شبکه‌ی مستقل با معماری زیر پیاده‌سازی شد:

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

این معماری به‌عنوان بخش اختصاصی پیاده‌سازی انتخاب شد و در توضیحات معماری مقاله به همین شکل مشخص نشده بود.

#### ۶.۴. تنظیمات آموزش

به دلیل محدودیت سخت‌افزاری، تعداد Epochها از ۲۰۰ به ۱۰۰ کاهش داده شد؛ بنابراین آموزش با نصف تعداد Epochهای مقاله انجام شد.

همچنین به دلیل قطعی برق، آموزش در دو مرحله انجام شد:

| مرحله | زمان | Categoryها | مدت |
|---|---|---|---:|
| اول | 03:15 تا 08:15 | 1 تا 9 | ۵ ساعت |
| دوم | 16:00 تا 19:30 | 10 تا 15 | ۳.۵ ساعت |
| **مجموع** | | **۱۵ Category** | **۸.۵ ساعت** |

در مجموع، آموزش ۱۵ Detection Head با ۱۰۰ Epoch برای هر Head حدود **۸ ساعت و ۳۰ دقیقه** زمان برد.

Notebook اصلی آموزش: `Detection_Heads.ipynb`

### ۷. ارزیابی

پس از آموزش، عملکرد Detection Headها برای هر ۱۵ Category با معیارهای زیر ارزیابی شد:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

نتایج به‌صورت جداگانه برای هر Category ذخیره شدند.

**نکته:** نتایج فعلی مربوط به Image-level Evaluation هستند و نباید با Pixel-level Localization Metrics اشتباه گرفته شوند.

---

## نتایج و تصاویر

### توزیع Dataset

![Dataset Distribution](reports/figures/dataset_distribution.png)

### نتایج ارزیابی

| Category | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|
| bottle | 0.7590 | 0.8630 | 0.7817 |
| cable | 0.6133 | 0.7603 | 0.9164 |
| capsule | 0.8788 | 0.9310 | 0.8197 |
| carpet | 0.8291 | 0.8990 | 0.9474 |
| grid | 0.7564 | 0.8504 | 0.8605 |
| hazelnut | 0.7000 | 0.8092 | 0.9954 |
| leather | 0.7823 | 0.8720 | 1.0000 |
| metal_nut | 0.8087 | 0.8942 | 0.9976 |
| pill | 0.8862 | 0.9356 | 0.9078 |
| screw | 0.7688 | 0.8412 | 0.7827 |
| tile | 0.7179 | 0.8358 | 0.9744 |
| toothbrush | 0.7143 | 0.8333 | 0.8000 |
| transistor | 0.4100 | 0.5755 | 0.9400 |
| wood | 0.8608 | 0.9160 | 0.9719 |
| zipper | 0.9073 | 0.9426 | 0.9120 |

### ساختار اصلی پروژه

```text
Implementation/
├── Data/
│   └── MVTec-AD/
│
├── notebooks/
│   ├── feature_extraction.ipynb
│   ├── CAC.ipynb
│   ├── CIM.ipynb
│   ├── LFR.ipynb
│   ├── Detection_Heads_Bottle_Benchmark.ipynb
│   └── Detection_Heads.ipynb
│
├── src/
│
├── weights/
│   └── resnet/
│
├── categories/
│   ├── category_anchors/
│   ├── category_assignments/
│   ├── global_features/
│   ├── local_features/
│   ├── projected_features/
│   ├── routing/
│   └── detection_heads/
│
└── reports/
    ├── figures/
    ├── inference/
    ├── samples/
    └── tables/
```

## ملاحظات فنی

- تعداد Epochها به دلیل محدودیت سخت‌افزاری از ۲۰۰ به ۱۰۰ کاهش یافت.
- Batch Size برابر 32768 پس از Benchmark روی Category `bottle` انتخاب شد.
- آموزش به دلیل قطعی برق در دو مرحله انجام شد.
- معماری Detection Head به‌صورت اختصاصی با لایه‌های `1536 → 1024 → 1` و ReLU پیاده‌سازی شد.
- زمان کل آموزش ۱۵ Head حدود ۸ ساعت و ۳۰ دقیقه بود.