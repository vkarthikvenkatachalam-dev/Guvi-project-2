import logging
from typing import List, Dict

import pandas as pd
from config.config_loader import Config

logger = logging.getLogger(__name__)


class DataReader:
    @staticmethod
    def get_login_data() -> List[Dict]:
        logger.info("Loading login data from Excel and CSV via pandas...")

        df_excel = pd.read_excel(
            str(Config.DataFiles.EXCEL),
            sheet_name="Sheet1",
            dtype=str
        ).dropna(how="all")

        df_csv = pd.read_csv(
            str(Config.DataFiles.CSV),
            dtype=str,
            keep_default_na=False
        ).dropna(how="all")

        # ✅ Normalize column names first
        df_excel.columns = df_excel.columns.str.strip().str.lower().str.replace(" ", "_")
        df_csv.columns   = df_csv.columns.str.strip().str.lower().str.replace(" ", "_")

        # ✅ Rename expected_results → expected_result (Excel fix)
        df_excel = df_excel.rename(columns={"expected_results": "expected_result"})
        df_csv   = df_csv.rename(columns={"expected_results": "expected_result"})

        # ✅ Strip whitespace
        df_excel = df_excel.apply(
            lambda c: c.str.strip() if c.dtype == "object" else c
        )
        df_csv = df_csv.apply(
            lambda c: c.str.strip() if c.dtype == "object" else c
        )

        # ✅ Drop invalid rows
        df_excel = df_excel[
            df_excel["user_name"].notna() &
            df_excel["user_name"].str.strip().ne("") &
            df_excel["expected_result"].notna() &
            df_excel["expected_result"].str.strip().ne("")
        ]

        df_csv = df_csv[
            df_csv["user_name"].notna() &
            df_csv["user_name"].str.strip().ne("") &
            df_csv["expected_result"].notna() &
            df_csv["expected_result"].str.strip().ne("")
        ]

        # Tag source
        df_excel = df_excel.assign(source="excel")
        df_csv   = df_csv.assign(source="csv")

        # Merge and deduplicate
        df_merged = pd.concat([df_excel, df_csv], ignore_index=True)
        df_merged = df_merged.drop_duplicates(
            subset=["test_case_id"], keep="first"
        )
        df_merged = df_merged.reset_index(drop=True)

        rows = df_merged.to_dict(orient="records")

        logger.info(
            f"Merged login data: {len(rows)} valid rows "
            f"(Excel: {len(df_excel)}, CSV: {len(df_csv)})"
        )
        logger.debug(f"Columns after merge: {list(df_merged.columns)}")
        return rows






