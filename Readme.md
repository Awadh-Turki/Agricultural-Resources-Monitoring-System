# Jr.Market — Agricultural Resources Monitoring System
# نظام مراقبة الموارد الزراعية وإرشاد المزارعين

A Python command-line application that combines an agricultural marketplace with a seasonal planting advisory system for farmers and customers.

تطبيق تفاعلي بلغة بايثون (Python) يجمع بين متجر إلكتروني للمنتجات والمعدات الزراعية ونظام إرشادي ذكي لمساعدة المزارعين في اختيار المحاصيل المناسبة حسب الفصول.

---

## Key Features | أبرز المميزات

- **User Authentication & Persistence | إدارة الحسابات وحفظ البيانات:**
  Account registration and login system storing user profiles, locations, and persistent shopping carts in JSON format.
  نظام تسجيل دخول وإنشاء حسابات يحفظ بيانات المستخدمين ومواقعهم وسلة المشتريات تلقائياً بصيغة JSON.

- **Agricultural Storefront & Dynamic Cart | المتجر الزراعي والسلة الذكية:**
  Browse products across four categories (**Vegetables, Fruits, Plants, Tools** with size variants), add quantities to cart, and generate itemized cash invoices.
  استعراض المنتجات عبر 4 أقسام (**الخضروات، الفواكه، النباتات، والأدوات الزراعية** مع دعم الأحجام)، وإضافة الكميات للسلة وإصدار فاتورة مفصلة.

- **Inventory Management (CRUD) | إدارة المخزون:**
  Add, edit, and delete agricultural items dynamically with automatic JSON file updates.
  إمكانية إضافة منتجات جديدة أو تعديلها أو حذفها مع حفظ التغييرات مباشرة في الملفات.

- **Seasonal Farmer Advisory Engine | المستشار الزراعي الموسمي:**
  Recommends suitable crops by season (*Spring, Summer, Autumn, Winter*), checks planting compatibility, and displays cultivation methods and harvest durations.
  يقترح على المزارع طرق الزراعة ومدة الحصاد لكل محصول، وينبّهه إذا كان الفصل المختار غير مناسب للزراعة.

- **Customer Support Module | خدمة العملاء:**
  Displays direct support contact channels from the main menu.
  قائمة مخصصة لعرض قنوات التواصل والدعم الفني.

---

## Project Structure | هيكل الملفات

```text
agricultural-resources-monitoring-system/
├── docs/
│   ├── Presentation.pdf     # Visual overview | العرض التقديمي
│   └── Project_Report.pdf   # Full technical report | التقرير التقني والمخططات
├── main.py                  # Core application code | الكود الرئيسي للبرنامج
├── vegetables.json          # Vegetables data | بيانات الخضروات
├── fruits.json              # Fruits data | بيانات الفواكه
├── plants.json              # Plants data | بيانات النباتات
├── tools.json               # Agricultural tools data | بيانات الأدوات الزراعية
└── README.md                # Bilingual documentation | ملف التوثيق باللغتين
