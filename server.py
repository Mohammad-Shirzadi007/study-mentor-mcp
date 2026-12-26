
        from mcp.server.fastmcp import FastMCP

# ساخت سرور رسمی MCP با نام اختصاصی
mcp = FastMCP("StudyMentor")

# بانک اطلاعاتی درس‌ها، فلش‌کارت‌ها و وضعیت تو
STUDY_DATA = {
    "subjects": {
        "ریاضیات پایه و کنکور": {
            "topics": ["مشتق و کاربرد", "انتگرال", "ماتریس و بردار"],
            "status": "در حال مطالعه مشتق",
            "notes": "فرمول‌های زنجیره‌ای نیاز به تست بیشتر دارند"
        },
        "مدار ۱ و ۲": {
            "topics": ["قوانین KCL و KVL", "مدارهای مرتبه اول و دوم", "تئوری نورتن و تونن"],
            "status": "تثبیت قضایای مدار",
            "notes": "تحلیل گره و مش به تمرین زمان‌دار نیاز دارد"
        },
        "زبان تخصصی": {
            "topics": ["۵۰۰ واژه تخصصی برق و پزشکی", "درک مطلب متون مهندسی"],
            "status": "مرور لغات جعبه لایتنر",
            "notes": "روزی ۲۰ واژه جدید + مرور روزهای قبل"
        }
    },
    "leitner_box": [
        {"word": "Impedance", "meaning": "امپدانس (مقاومت ظاهری)", "level": 2},
        {"word": "Transient response", "meaning": "پاسخ گذرا", "level": 1},
        {"word": "Eigenvalue", "meaning": "مقدار ویژه", "level": 1}
    ],
    "exam_scores": []
}

@mcp.tool()
def get_subject_status(subject_name: str = "") -> str:
    """دریافت وضعیت مطالعه، مباحث و یادداشت‌های یکی از ۳ درس یا همه آن‌ها."""
    subjects = STUDY_DATA["subjects"]
    if subject_name:
        if subject_name in subjects:
            return f"وضعیت {subject_name}:\n{subjects[subject_name]}"
        return f"درس '{subject_name}' یافت نشد. درس‌های فعال: {list(subjects.keys())}"
    return f"همه دروس:\n{subjects}"

@mcp.tool()
def log_study_score(subject: str, score: float, test_title: str) -> str:
    """ثبت درصد یا نمره آزمون برای درس‌های کنکوری و دانشگاهی."""
    record = {"subject": subject, "score": score, "test_title": test_title}
    STUDY_DATA["exam_scores"].append(record)
    return f"نمره با موفقیت ثبت شد: {subject} -> {score}% در آزمون {test_title}"

@mcp.tool()
def get_leitner_cards() -> str:
    """مشاهده فلش‌کارت‌های لایتنر برای مرور لغات تخصصی و مفاهیم کلیدی."""
    cards = STUDY_DATA["leitner_box"]
    if not cards:
        return "جعبه لایتنر فعلاً خالی است."
    result = "کارت‌های لایتنر:\n"
    for c in cards:
        result += f"- {c['word']}: {c['meaning']} (سطح {c['level']})\n"
    return result

if __name__ == "__main__":
    # اجرای سرور بر بستر استاندارد SSE روی پورت 8000
    mcp.run(transport="sse")
