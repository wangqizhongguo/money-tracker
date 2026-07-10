import datetime
import json
import os

DATA_FILE = "records.json"


def load_records():
    """从文件加载记录"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_records(records):
    """保存记录到文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def add_record(records):
    """添加一条记录"""
    print("\n--- 添加记录 ---")
    record_type = input("输入类型（收入/支出）：")
    amount = float(input("输入金额："))
    note = input("输入备注（可选）：")

    record = {
        "type": record_type,
        "amount": amount,
        "note": note,
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    records.append(record)
    save_records(records)
    print(f"✅ 已添加：{record_type} {amount} 元")


def show_records(records):
    """显示所有记录"""
    print("\n--- 所有记录 ---")
    if not records:
        print("暂无记录")
        return

    for i, r in enumerate(records, 1):
        emoji = "💰" if r["type"] == "收入" else "💸"
        print(f"{i}. {emoji} [{r['date']}] {r['type']} {r['amount']} 元 | {r['note']}")

    # 计算余额
    total_income = sum(r["amount"] for r in records if r["type"] == "收入")
    total_expense = sum(r["amount"] for r in records if r["type"] == "支出")
    balance = total_income - total_expense

    print(f"\n📊 总收入：{total_income} 元")
    print(f"📊 总支出：{total_expense} 元")
    print(f"📊 当前余额：{balance} 元")


def main():
    records = load_records()

    while True:
        print("\n" + "=" * 30)
        print("  📒 个人记账本 v1.0")
        print("=" * 30)
        print("  1. 添加记录")
        print("  2. 查看所有记录")
        print("  3. 退出")
        print("=" * 30)

        choice = input("请选择操作（1/2/3）：")

        if choice == "1":
            add_record(records)
        elif choice == "2":
            show_records(records)
        elif choice == "3":
            print("👋 再见！")
            break
        else:
            print("❌ 无效选择，请重试")


if __name__ == "__main__":
    main()
