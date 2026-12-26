import os
from fastmcp import FastMCP

# ساخت سرور FastMCP
mcp = FastMCP("StudyMentor")

# بانک اطلاعاتی درس‌ها، فلش‌کارت‌ها و وضعیت مطالعه
STUDY_DATA = {
    "subjects": {
        "math": {
            "name": "ریاضیات پایه و کنکور",
            "topics": ["مشتق و کاربرد", "انتگرال"],
            "status": "در حال مطالعه مشتق",
            "notes": "تست‌های مبحث مشتق نیاز به تمرین بیشتر دارند."
        },
        "circuits": {
            "name": "مدار ۱ و ۲",
            "topics": ["تحلیل گره مشتق‌گرفته", "مدارهای مرتبه اول"],
            "status": "مسلط به مدارهای مرتبه اول",
            "notes": "فرمول‌های پاسخ پله و ضربه مرور شود."
        },
        "english": {
            "name": "زبان تخصصی",
            "topics": ["متون مهندسی پزشکی", "واژگان تخصصی برق"],
            "status": "در حال یادگیری واژگان",
            "notes": "هر روز ۱۰ اصطلاح جدید یادداشت شود."
        }
    },
    "leitner": {
        "box_1": ["مشتق زنجیره‌ای", "قانون کیشکوف"],
        "box_2": ["تبدیل لاپلاس مدار"],
        "box_3": []
    }
}

@mcp.tool()
def get_subject_status(subject_id: str) -> str:
    """دریافت وضعیت درس، موضوعات و یادداشت‌های مربوطه"""
    subject = STUDY_DATA["subjects"].get(subject_id)
    if not subject:
        return f"درس با شناسه '{subject_id}' پیدا نشد. درس‌های موجود: math, circuits, english"
    return f"📖 درس: {subject['name']}\n📌 وضعیت: {subject['status']}\n📝 یادداشت: {subject['notes']}"

@mcp.tool()
def log_study_score(subject_id: str, score: int, comment: str) -> str:
    """ثبت نمره آزمون یا تست برای درس مورد نظر"""
    subject = STUDY_DATA["subjects"].get(subject_id)
    if not subject:
        return f"درس '{subject_id}' نامعتبر است."
    return f"✅ نمره {score} برای درس '{subject['name']}' با موفقیت ثبت شد.\n💬 نظر: {comment}"

@mcp.tool()
def get_leitner_cards(box_number: int) -> str:
    """مشاهده کارت‌های موجود در جعبه لایتنر"""
    cards = STUDY_DATA["leitner"].get(f"box_{box_number}")
    if cards is None:
        return "شماره جعبه لایتنر باید بین ۱ تا ۳ باشد."
    return f"📦 کارت‌های جعبه {box_number}:\n" + ("\n".join(f"- {c}" for c in cards) if cards else "خالی است.")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    mcp.run(transport="http", host="0.0.0.0", port=port)
