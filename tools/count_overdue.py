"""從登記簿的 CSV 算出超過借期還沒歸還的本數。欄位：借出日、歸還日。"""
import csv
import datetime
import sys

LOAN_DAYS = 21


def overdue(rows, today):
    limit = datetime.timedelta(days=LOAN_DAYS)
    return sum(1 for r in rows if not r["歸還日"] and today - datetime.date.fromisoformat(r["借出日"]) > limit)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        print(f"逾期未還 {overdue(csv.DictReader(fh), datetime.date.today())} 本")
