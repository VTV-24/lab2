import papermill as pm
import os

os.makedirs("notebooks/runs", exist_ok=True)

# ==============================
# 1. PREPROCESSING + EDA
# ==============================
pm.execute_notebook(
    "notebooks/preprocessing_and_eda.ipynb",
    "notebooks/runs/preprocessing_and_eda_run.ipynb",
    parameters=dict(
        DATA_PATH="data/raw/online_retail.csv",
        COUNTRY="United Kingdom",
        OUTPUT_DIR="data/processed",

        # Tắt bớt plot để chạy batch nhanh & nhẹ RAM
        PLOT_REVENUE=False,
        PLOT_TIME_PATTERNS=False,
        PLOT_PRODUCTS=False,
        PLOT_CUSTOMERS=False,
        PLOT_RFM=False,
    ),
    kernel_name="python3",
)

# ==============================
# 2. BASKET PREPARATION
# ==============================
pm.execute_notebook(
    "notebooks/basket_preparation.ipynb",
    "notebooks/runs/basket_preparation_run.ipynb",
    parameters=dict(
        CLEANED_DATA_PATH="data/processed/cleaned_uk_data.csv",
        BASKET_BOOL_PATH="data/processed/basket_bool.parquet",
        INVOICE_COL="InvoiceNo",
        ITEM_COL="Description",
        QUANTITY_COL="Quantity",
        THRESHOLD=1,
    ),
    kernel_name="python3",
)

# ==============================
# 3. APRIORI MODELLING (GIẢM TẢI)
# ==============================
pm.execute_notebook(
    "notebooks/apriori_modelling.ipynb",
    "notebooks/runs/apriori_modelling_run.ipynb",
    parameters=dict(
        BASKET_BOOL_PATH="data/processed/basket_bool.parquet",
        RULES_OUTPUT_PATH="data/processed/rules_apriori_filtered.csv",

        # ⚠️ GIẢM ĐỘ PHỨC TẠP ĐỂ TRÁNH MEMORY ERROR
        MIN_SUPPORT=0.05,   # tăng support
        MAX_LEN=2,          # KHÔNG cho phép > 2-itemsets

        METRIC="lift",
        MIN_THRESHOLD=1.0,

        FILTER_MIN_SUPPORT=0.05,
        FILTER_MIN_CONF=0.3,
        FILTER_MIN_LIFT=1.2,
        FILTER_MAX_ANTECEDENTS=1,
        FILTER_MAX_CONSEQUENTS=1,

        TOP_N_RULES=20,

        # ❌ TẮT TOÀN BỘ PLOT NẶNG
        PLOT_TOP_LIFT=False,
        PLOT_TOP_CONF=False,
        PLOT_SCATTER=False,
        PLOT_NETWORK=False,
        PLOT_PLOTLY_NETWORK=False,
        PLOT_PLOTLY_SCATTER=False,
    ),
    kernel_name="python3",
)

# ==============================
# 4. FP-GROWTH MODELLING (CHÍNH)
# ==============================
pm.execute_notebook(
    "notebooks/fp_growth_modelling.ipynb",
    "notebooks/runs/fp_growth_modelling_run.ipynb",
    parameters=dict(
        BASKET_BOOL_PATH="data/processed/basket_bool.parquet",
        RULES_OUTPUT_PATH="data/processed/rules_fpgrowth_filtered.csv",

        MIN_SUPPORT=0.01,
        MAX_LEN=3,

        METRIC="lift",
        MIN_THRESHOLD=1.0,

        FILTER_MIN_SUPPORT=0.01,
        FILTER_MIN_CONF=0.3,
        FILTER_MIN_LIFT=1.2,
        FILTER_MAX_ANTECEDENTS=2,
        FILTER_MAX_CONSEQUENTS=1,

        TOP_N_RULES=20,

        # Có thể bật plot cho FP-Growth
        PLOT_TOP_LIFT=True,
        PLOT_TOP_CONF=True,
        PLOT_SCATTER=True,
        PLOT_NETWORK=True,
        PLOT_PLOTLY_SCATTER=True,
    ),
    kernel_name="python3",
)

# ==============================
# 5. SO SÁNH APRIORI vs FP-GROWTH (AN TOÀN RAM)
# ==============================
pm.execute_notebook(
    "notebooks/compare_apriori_fpgrowth.ipynb",
    "notebooks/runs/compare_apriori_fpgrowth_run.ipynb",
    parameters=dict(
        BASKET_BOOL_PATH="data/processed/basket_bool.parquet",

        # ⚠️ CHỈ so sánh ở cấu hình nhỏ
        MIN_SUPPORT=0.05,
        MAX_LEN=2,

        METRIC="lift",
        MIN_THRESHOLD=1.0,
    ),
    kernel_name="python3",
)

print("✅ Đã chạy xong pipeline an toàn bộ nhớ")
