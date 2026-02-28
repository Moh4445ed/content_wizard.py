#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import random

ideas_db = {
    "تسويق": [
        "5 طرق لزيادة التفاعل على حسابك",
        "أهم استراتيجيات التسويق في 2026",
        "كيفية جذب العملاء عبر المحتوى القصير"
    ],
    "تحفيز": [
        "ابدأ يومك بابتسامة وهدف واضح",
        "النجاح يحتاج لصبر ومثابرة يومية",
        "كل خطوة صغيرة تقرّبك من حلمك"
    ],
    "تقنية": [
        "أفضل 5 أدوات مجانية لصناعة المحتوى",
        "كيف تستخدم الذكاء الاصطناعي في تصميم الصور",
        "أحدث التحديثات في عالم الهواتف الذكية"
    ]
}

hashtags_db = {
    "تسويق": ["#MarketingTips", "#SocialMedia", "#GrowthHacks"],
    "تحفيز": ["#Motivation", "#Inspiration", "#DailyBoost"],
    "تقنية": ["#TechNews", "#AI", "#Innovation"]
}

def generate_idea(topic):
    return random.choice(ideas_db.get(topic, ["لا توجد أفكار لهذا الموضوع"]))

def generate_post(topic):
    idea = generate_idea(topic)
    hashtags = " ".join(random.sample(hashtags_db.get(topic, []), k=min(3, len(hashtags_db.get(topic, [])))))
    return f"{idea}\n{hashtags}"

def save_post(topic, content):
    folder = "Generated_Content"
    os.makedirs(folder, exist_ok=True)
    filename = os.path.join(folder, f"{topic}_post.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"تم حفظ المحتوى في {filename}")

def main():
    print("=== ContentWizard ===")
    print("اختر موضوعك:")
    for i, topic in enumerate(ideas_db.keys(), start=1):
        print(f"{i}. {topic}")
    
    choice = input("أدخل رقم الموضوع: ")
    try:
        topic = list(ideas_db.keys())[int(choice)-1]
    except (IndexError, ValueError):
        print("اختيار غير صالح!")
        return

    post = generate_post(topic)
    print("\n=== المحتوى المولد ===")
    print(post)

    save = input("\nهل تريد حفظ المحتوى؟ (نعم/لا): ").strip().lower()
    if save in ["نعم", "y", "yes"]:
        save_post(topic, post)

if __name__ == "__main__":
    main()
