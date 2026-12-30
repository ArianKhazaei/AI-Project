# Neural Lab
### محیط تعاملی طراحی، شبیه‌سازی، آموزش و تحلیل شبکه‌های عصبی مصنوعی

Neural Lab یک محیط مهندسی و تعاملی برای طراحی و آزمایش شبکه‌های عصبی مصنوعی است. این نرم‌افزار امکان ساخت بصری معماری شبکه، مدیریت و پیش‌پردازش داده‌ها، پیکربندی فرآیند آموزش و بررسی نتایج را در یک محیط یکپارچه فراهم می‌کند.

هدف اصلی پروژه، ساده‌سازی فرآیند توسعه مدل‌های یادگیری عمیق و فراهم‌کردن امکان کنترل و مشاهده مراحل مختلف آن بدون نیاز به پیاده‌سازی دستی تمام اجزای شبکه است.

---

## محیط نرم‌افزار

محیط اصلی Neural Lab از سه بخش مستقل اما مرتبط تشکیل شده است:

- **Architecture:** طراحی و پیکربندی معماری شبکه عصبی
- **Dataset:** بارگذاری، بررسی و پیش‌پردازش داده‌ها
- **Training:** تنظیمات آموزش، اجرای مدل و مشاهده نتایج

این بخش‌ها از طریق یک رابط کاربری مشترک در دسترس هستند و تنظیمات معماری، داده و آموزش در جریان کار با یکدیگر ارتباط دارند.

## 1. Architecture Studio

محیط طراحی معماری شبکه، فضای اصلی ساخت و ویرایش مدل‌های عصبی است. در این بخش، ساختار شبکه به‌صورت گرافی نمایش داده می‌شود و کاربر می‌تواند اجزای مختلف را به محیط طراحی اضافه کرده و ارتباط میان آن‌ها را مشخص کند.

![Neural Lab - Architecture Studio](report/Model.png)

### قابلیت‌ها

- طراحی بصری شبکه با استفاده از Node-Based Editor
- افزودن، حذف و اتصال اجزای شبکه
- تنظیم پارامترهای اختصاصی هر Node
- مشاهده و ویرایش ساختار اتصالات
- بررسی سازگاری ابعاد ورودی و خروجی
- مدیریت معماری‌های مختلف
- ذخیره و بارگذاری معماری

### اجزای قابل استفاده

| Component | کاربرد |
|---|---|
| Input | تعریف ورودی شبکه |
| Dense | لایه Fully Connected |
| Conv | لایه Convolutional |
| Pool | عملیات Pooling |
| Flatten | تبدیل داده چندبعدی به بردار |
| Dropout | کنترل Overfitting |
| BatchNorm | نرمال‌سازی فعال‌سازی‌ها |
| Activation | اعمال توابع فعال‌سازی |
| Add | ترکیب خروجی چند مسیر |
| SubModel | استفاده مجدد از معماری‌های ذخیره‌شده |

توابع فعال‌سازی قابل انتخاب شامل ReLU، Leaky ReLU، Sigmoid، Tanh، Softmax، GELU و ELU هستند.

### تنظیمات و تحلیل معماری

با انتخاب هر Node، پارامترهای مربوط به آن قابل مشاهده و ویرایش هستند. همچنین سیستم اعتبارسنجی، ساختار اتصالات و ابعاد Tensorها را بررسی می‌کند تا خطاهای احتمالی معماری پیش از آموزش شناسایی شوند.

---

## 2. Dataset Management

این بخش برای مدیریت مجموعه‌داده‌ها و آماده‌سازی آن‌ها جهت ورود به شبکه عصبی طراحی شده است.

![Neural Lab - Dataset Management](report/Data.png)

### قابلیت‌ها

- بارگذاری Dataset شخصی
- مشاهده ساختار و اطلاعات داده‌ها
- نمایش نمونه داده‌ها
- انتخاب Featureها و Target
- پشتیبانی از داده‌های جدولی و Tensor-based
- استفاده از Datasetهای آماده
- اتصال داده‌ها به معماری شبکه
- ذخیره و بارگذاری تنظیمات Dataset

### فرمت‌های پشتیبانی‌شده

| Format | توضیحات |
|---|---|
| CSV | داده‌های جدولی |
| Excel | فایل‌های XLS و XLSX |
| JSON | داده‌های ساختاریافته |
| NPY | آرایه‌های NumPy |
| NPZ | مجموعه آرایه‌های NumPy |
| MAT | داده‌های MATLAB |
| Parquet | داده‌های ستونی |

### Data Preprocessing

امکان تعریف مراحل پیش‌پردازش و اعمال آن‌ها پیش از آموزش فراهم شده است.

عملیات اصلی شامل:

- **Normalization:** نرمال‌سازی مقادیر داده
- **Flatten:** تبدیل Tensor چندبعدی به بردار
- **Permute:** تغییر ترتیب ابعاد
- **Reshape:** تغییر ساختار ابعادی Tensor

مراحل پیش‌پردازش به‌صورت قابل تنظیم مدیریت می‌شوند و ترتیب اجرای آن‌ها قابل تغییر است.

---

## 3. Training Studio

محیط آموزش برای اجرای مدل، کنترل فرآیند یادگیری و بررسی عملکرد شبکه طراحی شده است.

![Neural Lab - Training Studio](report/Train.png)

### تنظیمات آموزش

کاربر می‌تواند پارامترهای اصلی فرآیند آموزش را مشخص کند، از جمله:

- Number of Epochs
- Batch Size
- Learning Rate
- Optimizer
- Loss Function
- Training Configuration

### کنترل فرآیند آموزش

سیستم کنترل آموزش شامل امکانات زیر است:

| Control | عملکرد |
|---|---|
| Start | شروع آموزش |
| Pause | توقف موقت |
| Resume | ادامه آموزش |
| Step | اجرای مرحله‌ای آموزش |

### Training Monitoring

در زمان آموزش، وضعیت اجرای مدل و اطلاعات مربوط به Epochها دریافت و نمایش داده می‌شود.

اطلاعات قابل مشاهده شامل:

- Training Loss
- Validation Metrics
- Training Progress
- وضعیت اجرای Job
- تاریخچه معیارهای آموزش

ارتباط لحظه‌ای اطلاعات آموزش از طریق WebSocket برقرار می‌شود.

---

## 4. Model Persistence & Project Management

Neural Lab دارای سیستم مدیریت پروژه و ذخیره‌سازی مدل است. اطلاعات معماری، Dataset و وزن‌های آموزش‌دیده می‌توانند در قالب یک Package ذخیره و مجدداً بارگذاری شوند.

### فرمت ذخیره‌سازی

پروژه از فرمت اختصاصی `.ailab` استفاده می‌کند.

ساختار داخلی یک Package کامل:

```text
MNIST.ailab/
├── manifest.json
├── model/
│   └── architecture.json
├── data/
│   ├── metadata.json
│   └── mnist.npz
└── weights/
    └── model.pt
```

### قابلیت‌ها

- ذخیره معماری شبکه
- ذخیره اطلاعات Dataset و تنظیمات آن
- ذخیره وزن‌های مدل آموزش‌دیده
- بارگذاری مجدد Package
- مدیریت نام پروژه‌ها
- جلوگیری از بازنویسی ناخواسته اطلاعات
- Export و Import مدل‌های آموزش‌دیده
- ذخیره و استفاده مجدد از SubModelها

---

## 5. Technical Architecture

پروژه با معماری تفکیک‌شده Frontend و Backend توسعه داده شده است.

### Frontend

| Technology | کاربرد |
|---|---|
| React | ساخت رابط کاربری |
| TypeScript | توسعه ساختاریافته و Type-Safe |
| Vite | ابزار توسعه و Build |
| Tailwind CSS | طراحی رابط کاربری |
| React Flow | نمایش و ویرایش گراف شبکه |
| Recharts | نمایش نمودارهای آموزش |
| Lucide React | آیکون‌های رابط کاربری |

### Backend

| Technology | کاربرد |
|---|---|
| Python | زبان توسعه Backend |
| FastAPI | پیاده‌سازی API |
| PyTorch | ساخت و آموزش شبکه عصبی |
| NumPy | پردازش آرایه‌ها |
| Pandas | مدیریت داده‌های جدولی |
| SciPy | پردازش داده‌های علمی |

### Communication

ارتباط میان Frontend و Backend با استفاده از دو روش انجام می‌شود:

- **REST API:** مدیریت Dataset، معماری، پروژه‌ها و عملیات آموزش
- **WebSocket:** دریافت لحظه‌ای رویدادها و اطلاعات فرآیند آموزش

### Neural Engine

هسته محاسباتی پروژه بر پایه PyTorch توسعه داده شده است.

این بخش مسئولیت ساخت مدل، پردازش گراف معماری، آماده‌سازی داده، اجرای آموزش و ارزیابی مدل را بر عهده دارد.

سیستم انتخاب سخت‌افزار، در صورت دسترسی به CUDA از GPU استفاده می‌کند و در غیر این صورت اجرای محاسبات را به CPU منتقل می‌کند.

---

## 6. Project Structure

ساختار اصلی پروژه به شکل زیر سازمان‌دهی شده است:

```text
Neural-Lab/
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       │   ├── analysis/
│       │   ├── dataset/
│       │   ├── model/
│       │   ├── network/
│       │   ├── settings/
│       │   └── training/
│       │
│       ├── types/
│       ├── utils/
│       └── main.tsx
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── engine/
│   │   │   └── graph/
│   │   ├── parsers/
│   │   └── services/
│   │
│   ├── main.py
│   └── requirements.txt
│
├── datasets/
├── saves/
├── report/
├── Neural-Lab-Run.bat
└── README.md
```

### مسئولیت ماژول‌ها

**Frontend Components**
- `model`: محیط طراحی معماری و مدیریت مدل
- `dataset`: بارگذاری، نمایش و پیش‌پردازش داده
- `training`: تنظیمات و کنترل آموزش
- `network`: نمایش اجزای شبکه
- `settings`: تنظیم پارامترهای اجزا
- `analysis`: محاسبات و تحلیل مشخصات معماری

**Backend Modules**
- `api`: مدیریت درخواست‌های ارتباطی
- `engine`: هسته ساخت مدل و آموزش
- `engine/graph`: اعتبارسنجی، تحلیل ابعاد و کامپایل گراف شبکه
- `parsers`: خواندن فرمت‌های مختلف Dataset
- `services`: منطق پردازش داده، ذخیره‌سازی و مدیریت مدل‌ها

---

## 7. Installation & Execution

### Prerequisites

- Python 3.11
- Node.js
- npm
- pip

### Backend Setup

```powershell
cd backend

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt

uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Backend روی پورت `8000` اجرا می‌شود.

### Frontend Setup

در یک ترمینال جداگانه:

```powershell
cd frontend

npm ci
npm run dev -- --host 127.0.0.1
```

Frontend به‌صورت پیش‌فرض روی پورت `5173` در دسترس خواهد بود.

### Build

برای بررسی TypeScript و ساخت نسخه Production:

```powershell
cd frontend
npm run build
```

برای بررسی کدهای Frontend:

```powershell
npm run lint
```

---

## 8. Workflow

فرآیند معمول کار با Neural Lab به شکل زیر است:

```text
Architecture Design
        │
        ▼
Dataset Loading
        │
        ▼
Data Preprocessing
        │
        ▼
Dataset Preparation
        │
        ▼
Model Compilation
        │
        ▼
Training Configuration
        │
        ▼
Model Training
        │
        ▼
Training Monitoring
        │
        ▼
Model Evaluation
        │
        ▼
Save / Export Model
```

---

## 9. Project Goals

Neural Lab با هدف ایجاد یک محیط یکپارچه برای توسعه و آزمایش شبکه‌های عصبی طراحی شده است.

تمرکز اصلی پروژه بر موارد زیر است:

- کاهش پیچیدگی طراحی شبکه‌های عصبی
- فراهم‌کردن امکان طراحی بصری معماری
- یکپارچه‌سازی مدیریت داده و آموزش
- ایجاد ارتباط میان ساختار شبکه و ابعاد داده
- فراهم‌کردن امکان کنترل فرآیند یادگیری
- مدیریت و استفاده مجدد از مدل‌های توسعه‌یافته
- فراهم‌کردن بستری توسعه‌پذیر برای آزمایش معماری‌های مختلف

---

**Neural Lab — Design. Train. Analyze.**