#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات موقع ملخصاتي من قوالب + نصوص في مجلد _content."""
import json
import pathlib
import re
import sys

SITE = pathlib.Path(__file__).resolve().parent / "site"
CONTENT = SITE / "_content"
UPDATED = "٢٩ ديسمبر ٢٠٢٦"

GRADES = [
    dict(id="g1p", name="أولى إعدادي", stage="المرحلة الإعدادية", num="١",
         c1="#0891B2", c2="#22D3EE", sub="١٤ مادة",
         note="كل مواد أولى إعدادي اللي في قائمة الوزارة: الخمسة الأساسية + الدين الإسلامي والمسيحي والحاسب والمكتبات ومهارات الصناعة والإعلام التربوي والتربية الرياضية والصحية والمسرحية.",
         core=[("arabic", "لغة عربية", "نحو وقراءة وتعبير"),
               ("english", "لغة إنجليزية", "قواعد وكلمات وقراءة"),
               ("math", "رياضيات", "أعداد وحساب وجبر مبسّط"),
               ("science", "علوم", "المادة والطاقة والكائنات الحية"),
               ("social", "دراسات اجتماعية", "جغرافيا وتاريخ")],
         extra=[
               ("religion-islamic", "تربية دينية — إسلامي", "من كتاب الوزارة"),
               ("religion-christian", "تربية دينية — مسيحي", "من كتاب الوزارة"),
               ("ict", "حاسب وتكنولوجيا المعلومات", "من كتاب الوزارة"),
               ("library", "مكتبات ومهارات البحث", "من كتاب الوزارة"),
               ("industry", "مهارات الصناعة وريادة الأعمال", "من كتاب الوزارة"),
               ("media", "إعلام تربوي", "من كتاب الوزارة"),
               ("physical-health", "تربية رياضية وصحية", "من كتاب الوزارة"),
               ("theatre", "تربية مسرحية", "من كتاب الوزارة"),
               ("lang-en2", "إنجليزي — لغة تانية", "من كتاب الوزارة"),
               ],
         cards_only=["lang-en2"],
         tracks=[]),
    dict(id="g2p", name="تانية إعدادي", stage="المرحلة الإعدادية", num="٢",
         c1="#0D9488", c2="#2DD4BF", sub="١٤ مادة",
         note="كل مواد تانية إعدادي اللي في قائمة الوزارة: الخمسة الأساسية + الدين الإسلامي والمسيحي والحاسب والمكتبات ومهارات الصناعة والزراعة والإعلام التربوي والتربية الرياضية والصحية.",
         core=[("arabic", "لغة عربية", "نحو وقراءة وتعبير"),
               ("english", "لغة إنجليزية", "قواعد وكلمات وقراءة"),
               ("math", "رياضيات", "جبر وهندسة وإحصاء"),
               ("science", "علوم", "أجهزة الجسم والطاقة"),
               ("social", "دراسات اجتماعية", "جغرافيا وتاريخ")],
         extra=[
               ("religion-islamic", "تربية دينية — إسلامي", "من كتاب الوزارة"),
               ("religion-christian", "تربية دينية — مسيحي", "من كتاب الوزارة"),
               ("ict", "حاسب وتكنولوجيا المعلومات", "من كتاب الوزارة"),
               ("library", "مكتبات ومهارات البحث", "من كتاب الوزارة"),
               ("industry", "مهارات الصناعة وريادة الأعمال", "من كتاب الوزارة"),
               ("agriculture", "مهارات الزراعة وريادة الأعمال", "من كتاب الوزارة"),
               ("media", "إعلام تربوي", "من كتاب الوزارة"),
               ("physical-health", "تربية رياضية وصحية", "من كتاب الوزارة"),
               ("lang-en2", "إنجليزي — لغة تانية", "من كتاب الوزارة"),
               ],
         cards_only=["lang-en2"],
         tracks=[]),
    dict(id="g3p", name="تالتة إعدادي", stage="المرحلة الإعدادية", num="٣",
         c1="#7C3AED", c2="#A78BFA", sub="١٦ مادة",
         note="كل مواد تالتة إعدادي اللي في قائمة الوزارة: الخمسة الأساسية + الدين الإسلامي والمسيحي والحاسب ومهارات الصناعة وإدارة الأسرة والإعلام التربوي والتربية الرياضية والصحية والفنية والمسرحية.",
         core=[("arabic", "لغة عربية", "نحو وبلاغة وقراءة"),
               ("english", "لغة إنجليزية", "قواعد وكلمات وقراءة"),
               ("math", "رياضيات", "جبر وهندسة وإحصاء"),
               ("science", "علوم", "فيزياء وكيمياء وأحياء"),
               ("social", "دراسات اجتماعية", "جغرافيا وتاريخ")],
         extra=[
               ("religion-islamic", "تربية دينية — إسلامي", "من كتاب الوزارة"),
               ("religion-christian", "تربية دينية — مسيحي", "من كتاب الوزارة"),
               ("ict", "حاسب وتكنولوجيا المعلومات", "من كتاب الوزارة"),
               ("industry", "مهارات الصناعة وريادة الأعمال", "من كتاب الوزارة"),
               ("family", "مهارات إدارة الأسرة وريادة الأعمال", "من كتاب الوزارة"),
               ("media", "إعلام تربوي", "من كتاب الوزارة"),
               ("physical-health", "تربية رياضية وصحية", "من كتاب الوزارة"),
               ("art", "تربية فنية", "من كتاب الوزارة"),
               ("theatre", "تربية مسرحية", "من كتاب الوزارة"),
               ("lang-it", "إيطالي — لغة تانية", "من كتاب الوزارة"),
               ("lang-en2", "إنجليزي — لغة تانية", "من كتاب الوزارة"),
               ],
         cards_only=["lang-it", "lang-en2"],
         tracks=[]),
    dict(id="g1s", name="أولى ثانوي", stage="ثانوي — بكالوريا", num="١",
         c1="#1D4ED8", c2="#60A5FA", sub="٧ مواد في المجموع + الدين + ٤ لغات",
         note="أولى ثانوي هي السنة التمهيدية للبكالوريا. مواد المجموع: اللغة العربية، اللغة الأجنبية الأولى، التاريخ، الرياضيات، العلوم المتكاملة، الفلسفة والمنطق.",
         core=[("programming", "البرمجة والذكاء الاصطناعي", "من كتاب الوزارة — أولى ثانوي"),
               ("arabic", "لغة عربية", "نحو وأدب وقراءة"),
               ("english", "لغة أجنبية أولى", "قواعد وقراءة وكتابة"),
               ("history", "تاريخ", "تاريخ مصر والعالم"),
               ("math", "رياضيات", "جبر وهندسة وحساب مثلثات"),
               ("science", "علوم متكاملة", "فيزياء وكيمياء وأحياء"),
               ("philosophy", "فلسفة ومنطق", "مبادئ التفكير والفلسفة")],
         extra=[("religion-islamic", "تربية دينية — إسلامي", "من كتاب الوزارة — أولى ثانوي"),
                ("religion-christian", "تربية دينية — مسيحي", "من كتاب الوزارة — أولى ثانوي"),
                ("lang-fr", "فرنساوي — لغة تانية", "من كتاب الوزارة — أولى ثانوي"),
                ("lang-de", "ألماني — لغة تانية", "من كتاب الوزارة — أولى ثانوي"),
                ("lang-it", "إيطالي — لغة تانية", "من كتاب الوزارة — أولى ثانوي"),
                ("lang-es", "إسباني — لغة تانية", "من كتاب الوزارة — أولى ثانوي")],
         cards_only=["lang-fr", "lang-de", "lang-it", "lang-es"],
         tracks=[]),
    dict(id="g2s", name="تانية ثانوي عام", stage="ثانوي عام", num="٢",
         c1="#1D4ED8", c2="#0EA5E9", sub="١٤ مادة من قائمة الوزارة",
         note="دي مواد تانية ثانوي في نظام الثانوية العامة، زي ما هي في مكتبة كتب الوزارة: اللغة العربية، واللغة الأجنبية الأولى، والرياضيات، والتاريخ، ومعاهم الكيمياء والفيزياء وجغرافيا التنمية وعلم النفس والاجتماع وتكنولوجيا المعلومات والمواطنة والتربية الدينية واللغات التانية.",
         core=[("arabic", "لغة عربية", "من كتاب الوزارة — تانية ثانوي"),
               ("english", "لغة إنجليزية — أولى", "من كتاب الوزارة — تانية ثانوي"),
               ("math", "رياضيات بحتة", "من كتاب الوزارة — تانية ثانوي"),
               ("math-general", "رياضيات عامة", "من كتاب الوزارة — تانية ثانوي"),
               ("history", "تاريخ", "من كتاب الوزارة — تانية ثانوي")],
         extra=[("chem", "كيمياء", "من كتاب الوزارة — تانية ثانوي"),
                ("physics", "فيزياء", "من كتاب الوزارة — تانية ثانوي"),
                ("geography", "جغرافيا التنمية", "من كتاب الوزارة — تانية ثانوي"),
                ("psychology", "علم نفس واجتماع", "من كتاب الوزارة — تانية ثانوي"),
                ("applied-math", "تطبيقات الرياضيات", "من كتاب الوزارة — تانية ثانوي"),
                ("ict", "تكنولوجيا المعلومات والاتصال", "من كتاب الوزارة — تانية ثانوي"),
                ("citizenship", "المواطنة وحقوق الإنسان", "من كتاب الوزارة — تانية ثانوي"),
                ("religion-islamic", "تربية دينية — إسلامي", "من كتاب الوزارة — تانية ثانوي"),
                ("religion-christian", "تربية دينية — مسيحي", "من كتاب الوزارة — تانية ثانوي"),
                ("lang-en2", "إنجليزي — لغة تانية", "من كتاب الوزارة — تانية ثانوي"),
                ("lang-fr", "فرنساوي — لغة أجنبية تانية", "من كتاب الوزارة — تانية ثانوي",
                 "فرنساوي — لغة أجنبية تانية — تانية ثانوي عام — ملخص من كتاب الوزارة | ملخصاتي"),
                ("lang-de", "ألماني — لغة تانية", "من كتاب الوزارة — تانية ثانوي"),
                ("lang-es", "إسباني — لغة تانية", "من كتاب الوزارة — تانية ثانوي"),
                ("lang-it", "إيطالي — لغة تانية", "من كتاب الوزارة — تانية ثانوي")],
         extra_title="باقي مواد قائمة الوزارة",
         extra_sub="كلها موجودة في مكتبة كتب الوزارة للصف التاني الثانوي (الثانوي العام).",
         tracks=[]),

    # --- تانية ثانوي بكالوريا: هيكل قرار وزاري ١٩٥ لسنة ٢٠٢٦، والكتب لسه مش في مكتبة الوزارة ---
    dict(id="g2sb", name="تانية ثانوي بكالوريا", stage="ثانوي — بكالوريا", num="٢",
         c1="#7C3AED", c2="#A78BFA", sub="٣ مواد أساسية + مادة تخصصية",
         note="نظام البكالوريا في تانية ثانوي: ٣ مواد أساسية لكل الطلبة (اللغة العربية، اللغة الأجنبية الأولى، التاريخ المصري) في المجموع، ومادة تخصصية واحدة حسب مسارك في المجموع، والثقافة المالية خارج المجموع، والتربية الرياضية نشاط. إجمالي ٢٧ حصة في الأسبوع.",
         books_note="كتب تانية ثانوي بكالوريا لسه مش منشورة في مكتبة كتب الوزارة (اتأكدنا من الموقع الرسمي يوم ٢٩ ديسمبر ٢٠٢٦ — المكتبة فيها الثانوي العام بس). فالملخصات هنا مكتوبة من كتب المادة نفسها في الثانوي العام لحد ما تنزل كتب البكالوريا، وكل مادة مكتوب عليها إنها ملخص العام.",
         link_to={"arabic": "g2s-arabic", "english": "g2s-english", "history": "g2s-history",
                  "chem": "g2s-chem", "physics": "g2s-physics", "math": "g2s-math",
                  "programming": "g2s-programming", "psychology": "g2s-psychology",
                  "accounting": "g2s-accounting", "business": "g2s-business",
                  "lang-choice": "g2sb-lang-choice",
                  "lang-en2": "g2s-lang-en2", "lang-fr": "g2s-lang-fr", "lang-de": "g2s-lang-de",
                  "lang-es": "g2s-lang-es", "lang-it": "g2s-lang-it", "financial": "g2s-financial"},
         core=[("arabic", "لغة عربية", "٦ حصص — في المجموع"),
               ("english", "لغة أجنبية أولى", "٦ حصص — في المجموع"),
               ("history", "التاريخ المصري", "٦ حصص — في المجموع")],
         extra=[("financial", "الثقافة المالية", "حصتين — خارج المجموع")],
         extra_title="مواد إضافية لكل المسارات",
         extra_sub="الثقافة المالية مادة دراسية لكن درجاتها مش بتتضاف للمجموع، والتربية الرياضية نشاط إجباري عملي.",
         tracks=[
             dict(id="med", name="مسار الطب وعلوم الحياة", desc="تختار مادة واحدة: الفيزياء أو الرياضيات (٦ حصص).",
                  subjects=[("physics", "فيزياء", "اختيار تخصصي — ٦ حصص"),
                            ("math", "رياضيات", "اختيار تخصصي — ٦ حصص")]),
             dict(id="eng", name="مسار الهندسة وعلوم الحاسب", desc="تختار مادة واحدة: الكيمياء أو البرمجة والذكاء الاصطناعي (٦ حصص).",
                  subjects=[("chem", "كيمياء", "اختيار تخصصي — ٦ حصص"),
                            ("programming", "البرمجة والذكاء الاصطناعي", "اختيار تخصصي — ٦ حصص")]),
             dict(id="bus", name="مسار الأعمال", desc="تختار مادة واحدة: المحاسبة أو إدارة الأعمال (٦ حصص).",
                  subjects=[("accounting", "المحاسبة", "اختيار تخصصي — ٦ حصص"),
                            ("business", "إدارة الأعمال", "اختيار تخصصي — ٦ حصص")]),
             dict(id="arts", name="مسار الآداب والفنون", desc="تختار مادة واحدة: علم النفس أو اللغة الأجنبية الثانية (٦ حصص).",
                  subjects=[("psychology", "علم النفس", "اختيار تخصصي — ٦ حصص"),
                            ("lang-choice", "لغة أجنبية تانية", "اختار لغتك من خمس لغات — ٦ حصص")]),
         ]),

    dict(id="g3s", name="تالتة ثانوي عام", stage="ثانوي عام", num="٣",
         c1="#0B1220", c2="#334155", sub="٢١ مادة من قائمة الوزارة",
         note="تالتة ثانوي لسه بنظام الثانوية العامة (قانون البكالوريا ما اتطبقش عليها). المواد اللي هنا هي اللي في مكتبة كتب الوزارة للصف التالت الثانوي: مواد أساسية لكل الطلبة، ومواد تانية حسب شعبتك (علمي أو أدبي).",
         core=[("arabic", "لغة عربية", "من كتاب الوزارة — تالتة ثانوي"),
               ("religion-islamic", "تربية دينية — إسلامي", "نجاح ورسوب، خارج المجموع"),
               ("religion-christian", "تربية دينية — مسيحي", "نجاح ورسوب، خارج المجموع")],
         extra=[("english", "لغة إنجليزية", "من كتاب الوزارة — تالتة ثانوي"),
                ("national", "تربية وطنية", "من كتاب الوزارة — تالتة ثانوي"),
                ("history", "تاريخ", "من كتاب الوزارة — تالتة ثانوي"),
                ("geo-politics", "جغرافيا سياسية", "من كتاب الوزارة — تالتة ثانوي"),
                ("psychology", "علم نفس واجتماع", "من كتاب الوزارة — تالتة ثانوي"),
                ("ict", "تكنولوجيا المعلومات والاتصال", "من كتاب الوزارة — تالتة ثانوي"),
                ("applied-math", "رياضيات تطبيقية", "من كتاب الوزارة — تالتة ثانوي"),
                ("lang-en2", "إنجليزي لغة تانية", "من كتاب الوزارة — تالتة ثانوي"),
                ("lang-fr", "فرنساوي لغة أولى", "من كتاب الوزارة — تالتة ثانوي"),
                ("lang-fr2", "فرنساوي لغة تانية", "من كتاب الوزارة — تالتة ثانوي"),
                ("lang-it", "إيطالي", "من كتاب الوزارة — تالتة ثانوي"),
                ("lang-de", "ألماني", "من كتاب الوزارة — تالتة ثانوي"),
                ("lang-es", "إسباني", "من كتاب الوزارة — تالتة ثانوي"),
                ("math", "رياضيات بحتة", "من كتاب الوزارة — تالتة ثانوي"),
                ("physics", "فيزياء", "من كتاب الوزارة — تالتة ثانوي"),
                ("chem", "كيمياء", "من كتاب الوزارة — تالتة ثانوي"),
                ("biology", "أحياء", "من كتاب الوزارة — تالتة ثانوي"),
                ("stats", "إحصاء", "من كتاب الوزارة — تالتة ثانوي")],
         cards_only=["physics", "chem", "biology"],
         extra_title="مواد تانية في منهج الوزارة",
         extra_sub="مواد موجودة في قائمة الوزارة للصف الدراسي.",
         tracks=[]),
]

ICONS = {"arabic": "ع", "english": "EN", "math": "∑", "math-general": "∑", "math-pure": "∑", "applied-math": "∑", "science": "⚛", "social": "د",
         "history": "⌛", "philosophy": "؟", "chem": "⚗", "programming": "&lt;/&gt;",
         "physics": "⚡", "accounting": "٪", "business": "▤", "psychology": "ن", "financial": "م", "religion-islamic": "☾", "religion-christian": "✝",
         "lang-choice": "🌐", "lang2": "FR", "lang-fr": "FR", "lang-fr2": "FR", "lang-de": "DE", "lang-es": "ES", "lang-it": "IT", "lang-en2": "EN", "religion": "☾", "math-high": "∑", "physics-high": "⚡",
         "programming": "&lt;/&gt;", "biology-high": "ح", "chem-high": "⚗", "econ-high": "↑", "geo-high": "خ", "stats": "▦"}

HEADER = """
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html">
      <img src="assets/img/logo-icon.png" alt="شعار ملخصاتي" width="40" height="40">
      <span class="brand-text"><strong>ملخصاتي</strong><small>ملخصات ومراجعات</small></span>
    </a>
    <nav class="nav">
      <a href="index.html#grades">الصفوف</a>
      <a href="index.html#ready">اللي متاح</a>
      <a href="plan.html">نظّم يومك</a>
      <a href="dev/">عن الموقع</a>
    </nav>
    <button class="nav-toggle" id="navToggle" type="button" aria-label="القائمة" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <img src="assets/img/logo-icon.png" alt="" width="34" height="34">
      <div><strong>ملخصاتي</strong><span>ملخصات ومراجعات — من أولى إعدادي لثالثة ثانوي</span></div>
    </div>
    <p class="footer-note">الملخصات دي للمراجعة السريعة، مش بديل عن الكتاب ولا عن شرح المدرس. أي حاجة عليها «راجع مع مدرسك» اتأكد منها قبل الامتحان.</p>
    <p class="credit">تطوير: أحمد رأفت</p>
    <div class="footer-links">
      <a href="index.html">الرئيسية</a>
      <a href="index.html#grades">الصفوف</a>
      <a href="plan.html">نظّم يومك</a>
      <a href="dev/">عن الموقع</a>
    </div>
  </div>
</footer>
"""


GATE = """
<div class="gate" id="subGate" hidden>
  <div class="gate-card" role="dialog" aria-modal="true" aria-labelledby="gateTitle">
    <h2 id="gateTitle">قبل ما تبدأ</h2>
    <p>الموقع مجاني بالكامل. اشترك في قناة ملخصاتي على واتساب عشان تعرف أول ما ننزّل ملخصات ومواد جديدة.</p>
    <a class="gate-btn gate-wa" href="https://whatsapp.com/channel/0029VbE3Z30GE56nyLFzd93w" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" fill="#fff"><path d="M17.5 14.4c-.3-.2-1.7-.9-2-1-.3-.1-.5-.2-.7.1-.2.3-.7 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.2-.5-2.3-1.4-.8-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6.1-.1.3-.4.5-.5.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5 0-.2-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4z"/><path d="M12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.4 1.3 4.9L2 22l5.2-1.3c1.4.8 3 1.3 4.8 1.3 5.5 0 10-4.5 10-10S17.5 2 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3.1.8.8-3-.2-.3C4 15 3.6 13.6 3.6 12 3.6 7.4 7.4 3.6 12 3.6S20.4 7.4 20.4 12 16.6 20.2 12 20.2z"/></svg>
      اشترك في قناة ملخصاتي على واتساب
    </a>
    <button class="btn btn-primary gate-open" id="gateOpen" type="button">افتح الموقع</button>
    <p class="gate-note">إحنا مش بنتحقق من الاشتراك — الموقع ملفات ثابتة، والزرار بيفتح لك الموقع على طول. الاشتراك اختيارك.</p>
    <p class="gate-credit">تطوير: <span>أحمد رأفت</span></p>
  </div>
</div>
<script>
(function(){
  var KEY = 'mlk_sub_v1';
  var gate = document.getElementById('subGate');
  if (!gate) return;
  var seen = false;
  try { seen = localStorage.getItem(KEY) === '1'; } catch (e) {}
  if (seen) { gate.hidden = true; return; }
  gate.hidden = false;
  document.body.style.overflow = 'hidden';
  var btn = document.getElementById('gateOpen');
  function close() {
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
    gate.hidden = true;
    document.body.style.overflow = '';
  }
  btn.addEventListener('click', close);
  gate.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();
</script>
<script>
(function(){
  var t = document.getElementById('navToggle'), n = document.querySelector('.nav');
  if (!t || !n) return;
  t.addEventListener('click', function(){
    var open = n.classList.toggle('open');
    t.setAttribute('aria-expanded', open ? 'true' : 'false');
    t.classList.toggle('is-open', open);
  });
  n.addEventListener('click', function(e){
    if (e.target.tagName === 'A') {
      n.classList.remove('open');
      t.setAttribute('aria-expanded', 'false');
      t.classList.remove('is-open');
    }
  });
})();
</script>
"""


def page(title, desc, body):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0B1220">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/logo-icon.png">
<link rel="stylesheet" href="assets/css/fonts.css?v=20261231j">
<link rel="stylesheet" href="assets/css/style.css?v=20261231j">
</head>
<body>
{HEADER}
{body}
{FOOTER}
{GATE}
</body>
</html>
"""


def ar(n):
    return str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))



AR_LETTER = re.compile(r"[\u0621-\u064A]")


def _load_bidi_visual():
    import importlib.util
    spec = importlib.util.spec_from_file_location("bidi_visual", str(pathlib.Path(__file__).with_name("bidi_visual.py")))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _load_bidi_audit():
    """bidi_audit.py هو مصدر قاعدة العزل الوحيدة — نفس القاعدة للمُعزِل وللبوابة."""
    import importlib.util
    path = pathlib.Path(__file__).resolve().parent / "bidi_audit.py"
    if not path.exists():
        raise SystemExit(f"bidi gate: {path} is missing; the gate and the isolator cannot run. Restore it from the repo (dev/bidi_audit.py).")
    spec = importlib.util.spec_from_file_location("bidi_audit", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bidi_audit = _load_bidi_audit()
bidi_visual = _load_bidi_visual()
FORMULA_RE = re.compile(r'<div class="formula"([^>]*)>(.*?)</div>', re.S)


def _wrap_runs(text):
    """يعزل كل رن رياضة محتاج عزل جوه نص عربي — نفس قاعدة bidi_audit بالظبط."""
    def wrap(m):
        piece = m.group(0)
        if "unicode-bidi" in piece or not bidi_audit.needs_isolation(piece):
            return piece
        lead = piece[: len(piece) - len(piece.lstrip())]
        trail = piece[len(piece.rstrip()):]
        core = piece.strip()
        mark = ""
        while core and core[0] in ":;،":
            mark += core[0]
            core = core[1:]
        if not core:
            return piece
        return f'{lead}{mark}<span dir="ltr" style="unicode-bidi:isolate">{core}</span>{trail}'
    return bidi_audit.RUN.sub(wrap, text)


LTR_AR_TAG = re.compile(r'<(span|div|td|th|p|li|b|strong)([^>]*\bdir="ltr"[^>]*)>(.*?)</\1>', re.S)


def strip_ltr_arabic(html):
    """قناع: <span dir="ltr"> جواه كلام عربي بيلف الكلام العربي مقلوب.

    بنشيل dir="ltr" من العنصر ونسيبه للمُعزِل، اللي بيعزل الرموز اللاتينية جواه.
    عناصر العزل بتاعتنا (اللي فيها unicode-bidi) مش بتتلمس.
    """
    def repl(m):
        tag, attrs, body = m.group(1), m.group(2), m.group(3)
        if "unicode-bidi" in attrs:
            return m.group(0)
        plain = re.sub(r"<[^>]+>", "", body)
        # الأرقام العربية-هندية جوه عزل LTR بتتقلب زي الحروف العربية بالظبط (٣√-٢ -> ٢-√٣)
        if not AR_LETTER.search(plain) and not re.search(r"[\u0660-\u0669\u06F0-\u06F9]", plain):
            return m.group(0)
        attrs2 = re.sub(r'\s*dir="ltr"', "", attrs)
        return f"<{tag}{attrs2}>{body}</{tag}>"
    for _ in range(4):
        new = LTR_AR_TAG.sub(repl, html)
        if new == html:
            break
        html = new
    return html


def fix_formula_dir(html):
    """كل بلوك معادلة ياخد اتجاهه من محتواه: عربي (س، ص، د) → rtl، لاتيني → ltr."""
    def repl(m):
        attrs, body = m.group(1), m.group(2)
        if "dir=" in attrs:
            return m.group(0)
        plain = re.sub(r"<[^>]+>", "", body)
        if not AR_LETTER.search(plain):
            return f'<div class="formula"{attrs} dir="ltr">{body}</div>'
        # بلوك عربي: نعزل كل توكن لاتيني (H₂O، (CH₂)₂، n) عشان ما يتقلبش جوه السطر العربي
        def iso(m):
            tok = m.group(0)
            if re.search(r"[A-Za-z]", tok) and len(tok.strip()) > 1:
                return f'<span dir="ltr" style="unicode-bidi:isolate">{tok}</span>'
            return tok
        # العزل بيتشغل على النص بس: الوسوم (<sub>، <sup>، <b>) بتفضل زي ما هي
        out = []
        for tok in TOKEN_RE.finditer(body):
            s = tok.group(0)
            if s.startswith("<"):
                out.append(s)
            else:
                out.append(_wrap_runs(s))
        body2 = "".join(out)
        return f'<div class="formula"{attrs} dir="rtl">{body2}</div>'
    return FORMULA_RE.sub(repl, html)



# توكن فيه حروف لاتينية + رقم لاتيني أو رقم سفلي جوه سطر عربي: بيتقلب أو قوسه بيتعكس في bidi
PROSE_MATH = bidi_audit.RUN
LATIN_LETTER = re.compile(r"[A-Za-z]")
LATIN_NUM = re.compile(r"[0-9\u2080-\u209C\u00B9\u00B2\u00B3]")
AR_LETTER = re.compile(r"[\u0600-\u06FF]")

GUARDED_TAGS = {"script", "style", "code", "pre", "svg"}
# أي عنصر class فيه code (زي <div class="code">) بيتعامل ككود: مفيش تحويل تدوين ولا عزل جواه
CODE_CLASSES = {"code", "code-block", "codeblock", "snippet"}


def tag_guard(name, tag_html):
    """True لو العنصر ده كود/سكربت/تنسيق: محتواه ما يتلمسش."""
    if name in GUARDED_TAGS:
        return True
    cls = re.search(r'class\s*=\s*"([^"]*)"', tag_html)
    return bool(cls and CODE_CLASSES & set(cls.group(1).split()))
# علامة < في نص (زي «x < 0» من غير &lt;) مش وسم: الوسم لازم يبدأ بحرف أو / أو !
TOKEN_RE = re.compile(r"<(?:/?[A-Za-z][^>]*|![^>]*)>|(?:[^<]|<(?![A-Za-z/!]))+")


# علامة ^ أو _ فضلت في النص معناها تدوين خطي ما اتنضفش: نحوّلها لأس/رمز حقيقي
CARET = re.compile(r"([A-Za-z0-9\u0660-\u0669\u0621-\u064A\)\]\u2080-\u209C]{1,12})\^([A-Za-z0-9\u0660-\u0669\u0621-\u064A\+\-\u2212\(]{1,6})")
UNDER = re.compile(r"([A-Za-z\u0621-\u064A]{1,12})_([A-Za-z0-9\u0660-\u0669\u0621-\u064A\+\-]{1,6})")
UNDER_PAREN = re.compile(r"([A-Za-z\u0621-\u064A]{1,12})_\(([^)<]{1,10})\)")


def fix_linear_notation(html):
    """^ و _ اللي فضلوا في النص بيتحولوا <sup>/<sub> عشان الطالب ما يشوفش علامة تدوين.

    مش بيتحوّل حاجة جوه الكود (code/pre أو class فيه code) ولا جوه العناوين:
    العنوان بيان مش رياضة، واسم ملف زي add_term.php لازم يفضل زي ما هو.
    """
    out = []
    stack = []   # (tag, guarded)
    for tok in TOKEN_RE.finditer(html):
        s = tok.group(0)
        if s.startswith("<"):
            name = re.match(r"</?\s*([A-Za-z0-9]+)", s)
            name = name.group(1).lower() if name else ""
            if s.startswith("</"):
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == name:
                        del stack[i:]
                        break
            elif not s.endswith("/>") and name not in ("br", "img", "hr", "meta", "link", "input"):
                stack.append((name, tag_guard(name, s) or name in ("h1", "h2", "h3", "h4")))
            out.append(s)
            continue
        if any(g for _, g in stack) or ("^" not in s and "_" not in s):
            out.append(s)
            continue
        s = CARET.sub(lambda m: f"{m.group(1)}<sup>{m.group(2)}</sup>", s)
        s = UNDER_PAREN.sub(lambda m: f"{m.group(1)}<sub>{m.group(2)}</sub>", s)
        s = UNDER.sub(lambda m: f"{m.group(1)}<sub>{m.group(2)}</sub>", s)
        out.append(s)
    return "".join(out)


def isolate_prose_maths(html):
    """يعزل أي رياضة لاتينية جوه نص عربي (بره .formula وبره أي عنصر dir=ltr)."""
    out = []
    stack = []  # (tag, guarded)
    guarded = 0
    for tok in TOKEN_RE.finditer(html):
        s = tok.group(0)
        if s.startswith("<"):
            name = re.match(r"</?\s*([A-Za-z0-9]+)", s)
            name = name.group(1).lower() if name else ""
            if s.startswith("</"):
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == name:
                        del stack[i:]
                        break
            else:
                d = re.search(r'dir\s*=\s*"([^"]*)"', s)
                cls = re.search(r'class\s*=\s*"([^"]*)"', s)
                g = (d and d.group(1).lower() == "ltr") or (cls and "formula" in cls.group(1).split()) \
                    or tag_guard(name, s) or s.endswith("/>")
                if not s.endswith("/>") and name not in ("br", "img", "hr", "meta", "link", "input"):
                    stack.append((name, bool(g)))
            guarded = sum(1 for _, g in stack if g)
            out.append(s)
            continue
        if guarded:
            out.append(s)
            continue

        def wrap(m):
            piece = m.group(0)
            if not bidi_audit.needs_isolation(piece):
                return piece
            if "unicode-bidi" in piece:
                return piece
            lead = piece[: len(piece) - len(piece.lstrip())]
            trail = piece[len(piece.rstrip()):]
            core = piece.strip()
            # نقطة أو فاصلة أو نقطتين في أول الرن: علامة ترقيم عربي، مش رياضة — تفضل بره العزل
            mark = ""
            while core and core[0] in ":;،":
                mark += core[0]
                core = core[1:]
            if not core:
                return piece
            return f'{lead}{mark}<span dir="ltr" style="unicode-bidi:isolate">{core}</span>{trail}'

        out.append(PROSE_MATH.sub(wrap, s))
    return "".join(out)


_WRITTEN = set()   # كل صفحة بتتكتب في التشغيل ده — أي html قديم مش هنا بيتشال


FILE_TOK = re.compile(r"[A-Za-z0-9][A-Za-z0-9_\-]*_[A-Za-z0-9_.\-]*|[A-Za-z0-9][A-Za-z0-9_\-]*\.[A-Za-z]{2,5}\b")


def wrap_filenames(html):
    """ملف أو مسار أو دومين لاتيني جوه جملة عربية بيتلف: نقطة أو شرطة سفلية بتضيع في الترتيب.

    بنلف التوكن في <bdi dir="ltr"> عشان يتعزل كوحدة، وأي حاجة جوّه عزل أو bdi بنسيبها.
    """
    out = []
    safe = 0
    for m in re.finditer(r"<[^>]+>|[^<]+", html):
        seg = m.group(0)
        if seg.startswith("<"):
            low = seg.lower()
            if low.startswith("<bdi") or "unicode-bidi:isolate" in low or "unicode-bidi: isolate" in low:
                safe += 1
            elif low.startswith("</bdi") and safe:
                safe -= 1
            elif low.startswith("</span") and safe:
                safe -= 1
            out.append(seg)
            continue
        if safe or not AR_LETTER.search(seg) or not FILE_TOK.search(seg):
            out.append(seg)
            continue
        out.append(FILE_TOK.sub(lambda mm: '<bdi dir="ltr">%s</bdi>' % mm.group(0), seg))
    return "".join(out)


def write(name, text):
    """bdi مقدّس: أي ملف أو مسار جوّه ممنوع أي مُحوِّل تدوين يلمسه.

    الحالة: naho_general_TR1_1sec.pdf كان بيطلع naho<sub>genera</sub>l<sub>TR1</sub>.
    بنخزنه مؤقتًا بمكان شاغر، وبعد كل المُحوِّلات بنرجّعه زي ما هو.
    """
    keep = []

    def _stash(m):
        keep.append(m.group(0))
        return "{{BDI%d}}" % (len(keep) - 1)

    text = re.sub(r"<bdi\b[^>]*>.*?</bdi>", _stash, text, flags=re.S)
    built = isolate_prose_maths(fix_linear_notation(fix_formula_dir(strip_ltr_arabic(text))))
    built = wrap_filenames(built)

    def _restore(m):
        block = keep[int(m.group(1))]
        if not re.match(r"<bdi\b[^>]*dir=", block):
            block = block.replace("<bdi", '<bdi dir="ltr"', 1)
        return block

    built = re.sub(r"\{\{BDI(\d+)\}\}", _restore, built)
    (SITE / name).write_text(built, encoding="utf-8")
    _WRITTEN.add(name)


def sweep_stale_pages():
    """صفحة html من تشغيل قديم مش بتتكتب دلوقتي = صفحة شبح: تتشال قبل البوابة."""
    removed = []
    for p in sorted(SITE.glob("*.html")):
        if p.name not in _WRITTEN:
            p.unlink()
            removed.append(p.name)
    if removed:
        print("removed stale page(s):", ", ".join(removed))


def sid(g, s):
    return f"{g['id']}-{s[0]}"


COMPLETE = {"g2s-arabic", "g2s-chem", "g2s-physics", "g2s-religion-islamic",
            "g2s-ict", "g2s-math", "g2s-math-general", "g2s-history", "g2s-english"}  # مواد اتكتبت على القالب المعتمد كامل: شرح + تدريبات + أغلفة


def has_content(i):
    return (CONTENT / f"{i}.html").exists()


def is_complete(i):
    return i in COMPLETE


def all_subjects(g):
    """(subject tuple, track name or None)"""
    out = [(s, None) for s in g["core"]] + [(s, None) for s in g.get("extra", [])]
    for t in g["tracks"]:
        out += [(s, t["name"]) for s in t["subjects"]]
    return out


def stats(g):
    subs = all_subjects(g)
    ids = [(g.get("link_to") or {}).get(s[0]) or sid(g, s) for s, _ in subs]
    done = sum(1 for i in ids if is_complete(i))
    wip = sum(1 for i in ids if has_content(i) and not is_complete(i))
    return done, wip, len(subs)


def subject_card(g, s, track=None):
    i = (g.get("link_to") or {}).get(s[0]) or sid(g, s)
    icon = ICONS.get(s[0], "•")
    if is_complete(i):
        tag, cls = '<span class="tag tag-ready">متاح</span>', ""
    elif has_content(i):
        tag, cls = '<span class="tag tag-wip">قيد الإنشاء</span>', ""
    else:
        tag, cls = '<span class="tag tag-soon">قريبًا</span>', " soon"
    meta = f"{g['name']}" + (f" · {track}" if track else "")
    body = f"""        <span class="subject-icon">{icon}</span>
        <span class="subject-body">
          <strong>{s[1]}</strong>
          <span>{s[2]}</span>
          {tag}<span class="tag tag-term">الترم الأول</span>
        </span>"""
    if cls == " soon":
        # مفيش صفحة ورا الكارت، فمفيش رابط: الكارت بيقول الحقيقة بس
        return f"""      <div class="subject-card soon">
{body}
      </div>"""
    return f"""      <a class="subject-card" href="{i}.html">
{body}
      </a>"""


VOID = {"br", "img", "hr", "input", "meta", "link", "source", "area",
        "base", "col", "embed", "param", "track", "wbr"}


def _blocks(html):
    """يقسّم HTML سليم إلى عناصر من نفس المستوى (بدون مكتبات)."""
    out, depth, start, i, n = [], 0, 0, 0, len(html)
    while i < n:
        lt = html.find("<", i)
        if lt == -1:
            break
        if html.startswith("<!--", lt):
            e = html.find("-->", lt)
            i = n if e == -1 else e + 3
            continue
        gt = html.find(">", lt)
        if gt == -1:
            break
        tag = html[lt + 1:gt].strip()
        i = gt + 1
        if tag.startswith("/"):
            depth = max(0, depth - 1)
            if depth == 0:
                out.append(html[start:i])
                start = i
        elif tag.endswith("/"):
            if depth == 0:
                out.append(html[start:i])
                start = i
        else:
            name = re.split(r"[\s/>]", tag)[0].lower()
            if name in VOID:
                if depth == 0:
                    out.append(html[start:i])
                    start = i
            else:
                depth += 1
    tail = html[start:]
    if tail.strip():
        out.append(tail)
    return [b for b in out if b.strip()]


def _tlen(s):
    return len(re.sub(r"<[^>]+>", "", s).strip())


def _paginate(blocks, soft=650, hard=1450):
    """يجمع عناصر الدرس في صفحات بحجم مقروء، ويكسّر قبل العناوين الفرعية."""
    pages, cur, size = [], [], 0
    for b in blocks:
        is_head = bool(re.match(r"\s*<h[34]\b", b))
        if cur and size >= soft and (is_head or size + _tlen(b) > hard):
            pages.append(cur)
            cur, size = [], 0
        cur.append(b)
        size += _tlen(b)
    if cur:
        pages.append(cur)
    return pages or [[]]


UNIT_WORDS = ("الوحدة", "الباب", "المحور", "القسم")
SKIP_SUB = ("دروس الوحدة", "أفكار الوحدة", "أهم أفكار", "أفكار مهمة",
            "خلاصة سريعة", "اختبر نفسك", "أسئلة")


def _inner(m):
    inner = m.group(1) if m else ""
    inner = re.sub(r'^\s*<span class="n">.*?</span>', "", inner, flags=re.S).strip()
    title = re.sub(r"<(sup|sub)>(.*?)</\1>", _flat_math, inner, flags=re.S)
    title = re.sub(r"<[^>]+>", "", title).strip()
    title = re.sub(r"^[٠-٩\d]+\s*", "", title)
    return inner, title


def _h3_sections(body):
    """يقسّم جسم الوحدة عند عناوين h3 → [(title, inner, html)] وأول عنصر ممكن يكون مقدمة."""
    idxs = [m.start() for m in re.finditer(r"<h3\b", body)]
    out = []
    if idxs and idxs[0] > 0:
        out.append(("", "", body[:idxs[0]]))
    for k, pos in enumerate(idxs):
        end = idxs[k + 1] if k + 1 < len(idxs) else len(body)
        chunk = body[pos:end]
        m = re.match(r"<h3\b[^>]*>(.*?)</h3>", chunk, flags=re.S)
        inner, title = _inner(m)
        out.append((title, inner, chunk[m.end():] if m else chunk))
    return out



_SUP = str.maketrans("0123456789+-=()ni", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ")
_SUB = str.maketrans("0123456789+-=()aehijklmnoprstuvx", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ")


def _flat_math(m):
    """<sup>2</sup> -> ² و<sub>1</sub> -> ₁ عشان السطر المختصر ما يبقاش 2x بدل 2ˣ."""
    inner = re.sub(r"<[^>]+>", "", m.group(2))
    return inner.translate(_SUP if m.group(1) == "sup" else _SUB)


def _one_line(blocks, limit=130):
    """جملة واحدة من أول فقرة في الدرس."""
    for b in blocks:
        t = b.lstrip()
        if not t.startswith("<p"):
            continue
        t = re.sub(r"<(sup|sub)>(.*?)</\1>", _flat_math, t, flags=re.S)
        txt = re.sub(r"<[^>]+>", "", t)
        txt = re.sub(r"\s+", " ", txt).strip()
        txt = re.sub(r"^(المصدر|ملخص)[^.]*?", "", txt).strip() if txt.startswith("المصدر") else txt
        if len(txt) < 20:
            continue
        cut = txt[:limit]
        if len(txt) > limit:
            cut = cut.rsplit(" ", 1)[0] + "…"
        return cut
    return ""


_COVERS = {}


def _cover_fig(title):
    """صورة غلاف الدرس من <id>.covers.json (بتتطابق بعنوان الدرس)."""
    c = _COVERS.get(title) or {}
    src = c.get("src")
    if not src:
        return ""
    alt = (c.get("alt") or "").replace('"', "&quot;")
    cred = c.get("credit") or ""
    cap = f"<figcaption>{cred}</figcaption>" if cred else ""
    return (f'<figure class="cv-img"><img src="{src}" alt="{alt}" '
            f'loading="lazy">{cap}</figure>')


def with_lessons(content, meta=None):
    """قارئ الدروس: الدرس نفسه هو وحدة القراءة (مش الوحدة) — صفحة لكل جزء من الدرس."""
    idxs = [m.start() for m in re.finditer(r"<h2\b", content)]
    if len(idxs) < 2:
        return content, ""

    pre = content[:idxs[0]].strip()
    chunks = []
    for k, pos in enumerate(idxs):
        end = idxs[k + 1] if k + 1 < len(idxs) else len(content)
        chunks.append(content[pos:end])

    lessons = []          # dict(unit, unit_title, title, inner, anchor, anchor_on, num, blocks)
    unit_i, unit_title, n_in_unit = 0, "", 0
    for k, chunk in enumerate(chunks):
        m = re.match(r"<h2\b[^>]*>(.*?)</h2>", chunk, flags=re.S)
        inner, title = _inner(m)
        body = chunk[m.end():] if m else chunk
        is_unit = any(w in title for w in UNIT_WORDS)
        if is_unit and (title != unit_title):
            if unit_title or lessons:
                unit_i += 1
            unit_title = title
            n_in_unit = 0
        subs = _h3_sections(body)
        real = [s for s in subs if s[0] and not any(s[0].startswith(x) for x in SKIP_SUB)]
        split = bool(is_unit and len(real) >= 2 and _tlen(chunk) >= 1200)
        if split:
            intro = ""
            first = True
            for t, i2, html in subs:
                if not t or any(t.startswith(x) for x in SKIP_SUB):
                    intro += html
                    continue
                n_in_unit += 1
                lessons.append(dict(unit=unit_i, unit_title=unit_title, title=t, inner=i2,
                                    anchor=f"sec-{k + 1}" if first else "",
                                    anchor_on="unit" if first else "", num=n_in_unit,
                                    head=False, blocks=_blocks(intro + html)))
                intro, first = "", False
        else:
            n_in_unit += 1
            lessons.append(dict(unit=unit_i, unit_title=unit_title, title=title, inner=inner,
                                anchor=f"sec-{k + 1}", anchor_on="h2", num=n_in_unit,
                                head=bool(is_unit), blocks=_blocks(body)))

    pages = []
    for li, L in enumerate(lessons):
        for pi, chunk in enumerate(_paginate(L["blocks"])):
            pages.append(dict(lesson=li, unit=L["unit"], unit_title=L["unit_title"],
                              title=L["title"], inner=L["inner"], num=L["num"],
                              anchor=L["anchor"] if pi == 0 else "",
                              anchor_on=L["anchor_on"] if pi == 0 else "",
                              blocks=chunk, cont=pi > 0))

    by_lesson = {}
    for p in pages:
        by_lesson.setdefault(p["lesson"], []).append(p)
    # صفحة افتتاح الوحدة مش درس: مش بتتحسب في عدّاد الوحدة ولا في ترقيم الدروس
    _body_in_unit = {}
    for L in lessons:
        if not L.get("head"):
            _body_in_unit[L["unit"]] = _body_in_unit.get(L["unit"], 0) + 1
    _opener_ids = {id(L) for L in lessons
                   if L.get("head") and _body_in_unit.get(L["unit"], 0) > 0}

    def _is_unit_opener(L):
        """صفحة افتتاح وحدة: عنوان وحدة تحته دروس فعلية — مش درس."""
        return id(L) in _opener_ids

    def _review_label(L):
        """خلاصة سريعة / اختبر نفسك: صفحات مراجعة، مش دروس — ليها تسميتها مش رقم درس."""
        t = re.sub(r"^[\u0660-\u0669\d\s\.\-]+", "", (L["title"] or "").strip())
        if t.startswith("خلاصة"):
            return "مراجعة سريعة"
        if t.startswith("اختبر نفسك"):
            return "اختبر نفسك"
        return ""

    unit_counts, unit_seen = {}, {}
    lesson_num = {}
    for li, L in enumerate(lessons):
        if _is_unit_opener(L) or _review_label(L):
            continue
        unit_counts[L["unit"]] = unit_counts.get(L["unit"], 0) + 1
        unit_seen[L["unit"]] = unit_seen.get(L["unit"], 0) + 1
        lesson_num[li] = unit_seen[L["unit"]]

    meta = meta or {}
    c1 = meta.get("c1", "#14224A")
    c2 = meta.get("c2", "#1D4ED8")
    icon = meta.get("icon", "📘")
    gname = meta.get("grade", "")
    sname = meta.get("subject", "")
    track = meta.get("track") or ""
    crumb = " · ".join([x for x in (gname, sname, track) if x])

    html_pages, first_page, seen_unit = [], {}, set()
    i = 0
    if pre:
        html_pages.append('<section class="pg pg-intro" id="pg-intro" data-i="0" data-sec="intro" '
                          'data-lesson="intro" data-unit="" data-utitle="">'
                          '<p class="unit-tag">نظرة على المادة</p>' + pre +
                          '<p class="pg-foot"><span>مقدمة المادة</span></p></section>')
        i = 1
    for li, L in enumerate(lessons):
        bps = by_lesson.get(li, [])
        first_page[li] = i
        ut = (L["unit_title"] or "").replace('"', "&quot;")
        total_l = ar(len(bps) + 1)
        own_num = bool(re.match(r"^الدرس\b", L["title"]))
        c_unit = ar(unit_counts.get(L["unit"], L["num"]))
        opener = _is_unit_opener(L)
        review = _review_label(L)
        if review:
            badge = ""
            facts = [f'<span class="cv-fact">{review}</span>',
                     f'<span class="cv-fact">{total_l} صفحات</span>']
        elif opener:
            badge = ""
            facts = [f'<span class="cv-fact">افتتاح الوحدة</span>']
            if L["unit_title"]:
                facts.append(f'<span class="cv-fact">الوحدة فيها {c_unit} دروس</span>')
            facts.append(f'<span class="cv-fact">{total_l} صفحات</span>')
        elif own_num:
            badge = ""
            facts = [f'<span class="cv-fact">{total_l} صفحات</span>']
            if L["unit_title"]:
                facts.append(f'<span class="cv-fact">الوحدة فيها {c_unit} دروس</span>')
        else:
            badge = f'<span class="n">{ar(lesson_num.get(li, L["num"]))}</span>'
            facts = [f'<span class="cv-fact">الدرس {ar(lesson_num.get(li, L["num"]))} من {c_unit}</span>',
                     f'<span class="cv-fact">{total_l} صفحات</span>']
        facts_html = "".join(facts)
        unit_html = (f'<p class="cv-unit">{L["unit_title"]}</p>'
                     if (L["unit_title"] and not opener) else "")
        learn = _one_line(L["blocks"])
        learn_html = (f'<div class="cv-learn"><strong>إيه اللي هتتعلمه في الدرس ده</strong>'
                      f'<p>{learn}</p></div>') if learn else ""
        html_pages.append(
            f'<section class="pg pg-cover" id="pg-{i + 1}" data-i="{i}" '
            f'data-sec="{L["anchor"]}" data-lesson="{li}" data-unit="{L["unit"]}" '
            f'data-utitle="{ut}" style="--sc1:{c1};--sc2:{c2}">'
            f'<div class="cv-head"><span class="cv-icon">{icon}</span>'
            f'<span class="cv-meta">{crumb}</span></div>'
            f'{unit_html}'
            f'<h2 class="cv-title">{badge}{L["inner"] or L["title"]}</h2>'
            f'<div class="cv-facts">{facts_html}</div>'
            f'{_cover_fig(L["title"])}'
            f'{learn_html}'
            f'<p class="pg-foot"><span>غلاف الدرس</span></p></section>')
        i += 1
        for pi, p in enumerate(bps):
            finish = ('<button type="button" class="ln-finish" id="finish-' + str(li) + '">'
                      'إنهاء الدرس ← رجوع لدروس الوحدة</button>') if pi == len(bps) - 1 else ""
            head = ""
            if p["cont"]:
                head += f'<p class="pg-cont">تكملة درس: <b>{p["title"]}</b></p>\n'
            else:
                new_unit = p["unit_title"] and p["unit"] not in seen_unit
                if new_unit:
                    seen_unit.add(p["unit"])
                    aid = f' id="{p["anchor"]}"' if p["anchor_on"] == "unit" else ""
                    head += f'<p class="unit-tag"{aid}>{p["unit_title"]}</p>\n'
                hid = f' id="{p["anchor"]}"' if p["anchor_on"] == "h2" else ""
                _bn = "" if (_is_unit_opener(lessons[li]) or _review_label(lessons[li])) else f'<span class="n">{ar(lesson_num.get(li, p["num"]))}</span>'
                head += (f'<h2{hid}>{_bn}{p["inner"]}</h2>\n')
            put = (p["unit_title"] or "").replace('"', "&quot;")
            html_pages.append(
                f'<section class="pg" id="pg-{i + 1}" data-i="{i}" '
                f'data-sec="{p["anchor"]}" data-lesson="{li}" '
                f'data-unit="{p["unit"]}" data-utitle="{put}">{head}{"".join(p["blocks"])}'
                f'{finish}'
                f'</section>')
            i += 1

    items, prev_unit = [], None
    for li, L in enumerate(lessons):
        if L["unit_title"] and L["unit"] != prev_unit:
            items.append(f'<li class="ln-unit" data-unit="{L["unit"]}">{L["unit_title"]}</li>')
            prev_unit = L["unit"]
        fp = first_page.get(li, 0)
        lnb = "" if (re.match(r"^الدرس\b", L["title"]) or _is_unit_opener(L) or _review_label(L)) else f'<span class="ln-n">{ar(lesson_num.get(li, L["num"]))}</span>'
        items.append(f'<li data-unit="{L["unit"]}"><a href="#{L["anchor"] or "pg-" + str(fp + 1)}" '
                     f'data-i="{fp}" data-sec="{L["anchor"]}" data-lesson="{li}">'
                     f'{lnb}{L["title"]}</a></li>')
    total = ar(len(pages))
    n_lessons = ar(len(lesson_num))
    nav = ('<aside class="lesson-nav"><strong>دروس المادة</strong>'
           '<div class="ln-now" id="lnNow"></div>'
           '<details class="ln-menu" id="lnMenu">'
           '<summary><span class="ln-sum-t">دروس الوحدة</span>'
           f'<b class="ln-sum-c" id="lnCur">الدرس ١ من {n_lessons}</b>'
           '<i class="ln-sum-a">▾</i></summary>'
           f'<ol class="ln-list">{"".join(items)}</ol></details>'
           f'<div class="ln-prog" id="lnProg">صفحة ١ من {total}</div>'
           '<a class="lesson-top" href="#top">↑ أول الصفحة</a></aside>')

    body = ('<div id="reader" class="reader">' + "".join(html_pages) +
            '<div class="reader-nav" id="readerNav">'
            '<button type="button" class="rn-btn rn-prev" id="pgPrev">السابق ›</button>'
            f'<span class="rn-info">صفحة <b id="pgNow">1</b> من <span id="pgAll">{total}</span></span>'
            '<button type="button" class="rn-btn rn-next" id="pgNext">‹ التالي</button>'
            '</div></div>' + READER_JS)
    return body, nav


READER_JS = """
<script>(function(){
var root=document.getElementById('reader');
if(!root)return;
var pgs=[].slice.call(root.querySelectorAll('.pg'));
if(pgs.length<2)return;
document.documentElement.classList.add('js-paged');
var links=[].slice.call(document.querySelectorAll('.ln-list a[data-i]'));
var items=[].slice.call(document.querySelectorAll('.ln-list li[data-unit]'));
var unitNow=document.getElementById('lnNow');
var menu=document.getElementById('lnMenu');
var menuCur=document.getElementById('lnCur');
var isMobile=window.matchMedia('(max-width:900px)').matches;
if(menu){menu.open=true;}
var prev=document.getElementById('pgPrev'),next=document.getElementById('pgNext');
var nowEl=document.getElementById('pgNow'),allEl=document.getElementById('pgAll');
var prog=document.getElementById('lnProg');
var head=document.querySelector('.site-header');
var AR='٠١٢٣٤٥٦٧٨٩';
function ar(n){return String(n).split('').map(function(d){return AR[+d]||d;}).join('');}
function idxFromHash(){
  var h=(location.hash||'').replace('#','');
  if(!h)return 0;
  for(var k=0;k<pgs.length;k++){
    if(pgs[k].id===h||pgs[k].getAttribute('data-sec')===h)return k;
  }
  return 0;
}
function readerTop(){
  var r=root.getBoundingClientRect();
  var hh=head?head.getBoundingClientRect().height:0;
  var navEl=document.querySelector('.lesson-nav');
  if(navEl&&window.matchMedia('(max-width:900px)').matches){hh+=navEl.getBoundingClientRect().height+22;}
  return Math.max(0,Math.round(r.top+window.scrollY-hh-8));
}
function lessonSpan(i){
  var L=pgs[i].getAttribute('data-lesson'),s=i,e=i;
  while(s>0&&pgs[s-1].getAttribute('data-lesson')===L)s--;
  while(e<pgs.length-1&&pgs[e+1].getAttribute('data-lesson')===L)e++;
  return [i-s+1,e-s+1,s,e];
}
var idx=0;
function render(push){
  pgs.forEach(function(p,k){p.classList.toggle('is-on',k===idx);});
  var sp=lessonSpan(idx);
  if(prev)prev.disabled=(idx===0);
  if(next)next.disabled=(idx===pgs.length-1);
  var span=lessonSpan(idx);
  if(nowEl)nowEl.textContent=String(span[0]);
  if(allEl)allEl.textContent=String(span[1]);
  if(prog)prog.textContent=(span[1]===1
    ? 'صفحة '+ar(idx+1)+' من '+ar(pgs.length)+' في المادة'
    : 'صفحة '+span[0]+' من '+span[1]+' في الدرس');
  var cur=pgs[idx];
  var u=cur.getAttribute('data-unit'),ut=cur.getAttribute('data-utitle')||'';
  var L=cur.getAttribute('data-lesson');
  if(unitNow)unitNow.textContent=ut;
  if(menuCur){
    var curTitle=(function(){for(var k=0;k<links.length;k++){if(links[k].getAttribute('data-lesson')===L){return links[k].textContent.trim();}}return '';})();
    menuCur.textContent=curTitle||('الدرس '+ar(span[0]));
  }
  items.forEach(function(li){
    li.classList.toggle('is-off',!!ut&&li.getAttribute('data-unit')!==u);
  });
  links.forEach(function(a){
    var on=a.getAttribute('data-lesson')===L;
    a.classList.toggle('is-current',on);
    if(on&&a.parentNode&&a.parentNode.scrollIntoView&&window.matchMedia('(max-width:900px)').matches){
      a.parentNode.scrollIntoView({block:'nearest',inline:'center'});
    }
  });
  if(push){try{history.pushState({i:idx},'','#'+(cur.getAttribute('data-sec')||('pg-'+(idx+1))));}catch(e){location.hash='pg-'+(idx+1);}}
}
function go(n){
  var t=Math.max(0,Math.min(pgs.length-1,n));
  var moved=(t!==idx);
  idx=t;
  render(true);
  if(moved)window.scrollTo(0,readerTop());
}
if(prev)prev.addEventListener('click',function(){go(idx-1);});
if(next)next.addEventListener('click',function(){go(idx+1);});
links.forEach(function(a){
  a.addEventListener('click',function(e){
    e.preventDefault();
    go(parseInt(a.getAttribute('data-i'),10)||0);
    if(menu&&window.matchMedia('(max-width:900px)').matches){menu.open=false;}
  });
});
[].forEach.call(document.querySelectorAll('.ln-finish'),function(b){
  b.addEventListener('click',function(){
    if(menu){menu.open=true;}
    var nav=document.querySelector('.lesson-nav');
    if(nav){
      var top=nav.getBoundingClientRect().top+window.scrollY-(head?head.getBoundingClientRect().height:0)-10;
      window.scrollTo(0,Math.max(0,top));
    }
  });
});
document.addEventListener('keydown',function(e){
  var t=e.target||{};
  if(/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName||''))return;
  if(e.key==='ArrowLeft'){go(idx+1);}
  else if(e.key==='ArrowRight'){go(idx-1);}
});
window.addEventListener('popstate',function(){
  idx=idxFromHash();render(false);window.scrollTo(0,readerTop());
});
idx=idxFromHash();
render(false);
if(location.hash){
  window.scrollTo(0,readerTop());
  window.addEventListener('load',function(){window.scrollTo(0,readerTop());});
  setTimeout(function(){window.scrollTo(0,readerTop());},120);
}
})();</script>

"""

# ---------- home ----------
def build_home():
    cards, ready_cards = [], []
    for g in GRADES:
        done, wip, total = stats(g)
        if done:
            badge = f'<span class="tag tag-ready">{ar(done)} مواد جاهزة من {ar(total)}</span>'
        elif wip:
            badge = f'<span class="tag tag-wip">{ar(wip)} مواد قيد الإنشاء</span>'
        else:
            badge = '<span class="tag tag-soon">قريبًا</span>'
        cards.append(f"""      <a class="grade-card" href="{g['id']}.html" style="--c1:{g['c1']};--c2:{g['c2']}">
        <span class="grade-num">{g['num']}</span>
        <span class="grade-body"><strong>{g['name']}</strong><span>{g['sub']}</span>{badge}</span>
        <span class="grade-arrow">‹</span>
      </a>""")
        for s, track in all_subjects(g):
            i = sid(g, s)
            if is_complete(i):
                ready_cards.append(f"""      <a class="subject-card" href="{i}.html">
        <span class="subject-icon">{ICONS.get(s[0], '•')}</span>
        <span class="subject-body">
          <strong>{s[1]}</strong>
          <span>{g['name']}{(' · ' + track) if track else ''}</span>
          <p>{s[2]}</p>
        </span>
      </a>""")

    n_ready = len(ready_cards)
    body = f"""
<section class="hero hero--center">
  <div class="wrap">
    <div class="hero-logo"><img src="assets/img/logo-icon.png" alt="ملخصاتي" width="112" height="112"></div>
    <span class="eyebrow"><span class="dot"></span> النسخة الأولى — بنكمّل المواد واحدة واحدة</span>
    <h1>ملخصات ومراجعات<br><span class="accent">من أولى إعدادي لثالثة ثانوي</span></h1>
    <p>اختار صفك، وبعدها مادتك، واقرأ ملخص قصير تقدر تراجع منه قبل الامتحان.</p>
    <p class="term-line">الملخصات دي مبنية على كتب الترم الأول اللي الوزارة نزّلتها. لما ينزل كتاب الترم التاني هنضيفه.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="#grades">اختار صفك</a>
      <a class="btn btn-ghost" href="#ready">شوف اللي متاح دلوقتي</a>
    </div>
    <div class="stats">
      <div class="stat"><b>٧ صفوف</b><span>من أولى إعدادي لثالثة ثانوي</span></div>
      <div class="stat"><b>{'مادة واحدة' if n_ready == 1 else ar(n_ready) + ' مواد'}</b><span>ملخصات كاملة جاهزة</span></div>
      <div class="stat"><b>٤ مسارات</b><span>لتانية ثانوي بكالوريا</span></div>
    </div>
  </div>
</section>

<section class="section" id="grades">
  <div class="wrap">
    <div class="section-head">
      <h2>١. اختار صفك</h2>
      <p>كل صف فيه مواده. في تانية وتالتة ثانوي هتختار مسارك بعد كده.</p>
    </div>
    <div class="grades">
{chr(10).join(cards)}
    </div>
  </div>
</section>

<section class="section" id="ready" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap">
    <div class="section-head">
      <h2>متاح دلوقتي</h2>
      <p>المواد اللي ملخصاتها جاهزة للقراءة. الباقي بيتكتب وبيظهر هنا أول ما يخلص.</p>
    </div>
    <div class="subjects">
{chr(10).join(ready_cards)}
    </div>
  </div>
</section>

<section class="section" id="samples">
  <div class="wrap">
    <div class="section-head">
      <h2>٢. من جوّه الملخصات</h2>
      <p>مش كلام عام عن المذاكرة — دي بدايات دروس حقيقية موجودة على الموقع دلوقتي.</p>
    </div>
    <div class="features">
      <div class="feature">
        <div class="ico"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5h9a3 3 0 0 1 3 3v11a2 2 0 0 0-2-2H4z"/><path d="M20 5h-2a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h2z"/></svg></div>
        <h3>كان وأخواتها — عربي</h3>
        <p>أفعال بتدخل على الجملة الاسمية فتقلب حكم الخبر. المبتدأ بيفضل مرفوع واسمه «اسم كان»، والخبر بيتنصب ويبقى «خبر كان».</p>
        <a class="more" href="g2s-arabic.html#sec-3">اقرأ الدرس</a>
      </div>
      <div class="feature">
        <div class="ico"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/></svg></div>
        <h3>الذرة: تلات حاجات بس — كيمياء</h3>
        <p>العدد الذري = عدد البروتونات = عدد الإلكترونات. العدد الكتلي = البروتونات + النيوترونات. من الرقمين دول بتعرف العنصر.</p>
        <a class="more" href="g2s-chem.html#sec-1">اقرأ الدرس</a>
      </div>
      <div class="feature">
        <div class="ico"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 6l-4 6 4 6M16 6l4 6-4 6"/></svg></div>
        <h3>البرمجة يعني إيه — برمجة</h3>
        <p>البرمجة إنك تكتب تعليمات مرتبة، والكمبيوتر ينفذها بالترتيب. الكمبيوتر مابيفهمش النية، بيفهم الأمر بالحرف.</p>
        <a class="more" href="g2s-programming.html#sec-1">اقرأ الدرس</a>
      </div>
    </div>
  </div>
</section>

<section class="section dev" id="dev">
  <div class="wrap">
    <div class="dev-card">
      <img class="dev-photo" src="assets/img/dev-ahmed.jpg" alt="أحمد رأفت" width="104" height="104">
      <div class="dev-body">
        <h2>قسم المطور</h2>
        <p class="dev-name">أحمد رأفت</p>
        <p>الموقع ده من بناء وتصميم وتحرير <strong>أحمد رأفت</strong> — طالب في تانية ثانوي، مهتم بالبرمجة وبناء المواقع.</p>
      </div>
    </div>
  </div>
</section>
"""
    write("index.html", page(
        "ملخصاتي — ملخصات ومراجعات من أولى إعدادي لثالثة ثانوي",
        "ملخصات ومراجعات مبسطة لكل المواد من أولى إعدادي لثالثة ثانوي، بالصف والمسار والمادة، مع أسئلة اختبر نفسك.",
        body))


# ---------- grade page ----------
def build_grade(g):
    blocks = []
    if g.get("books_note"):
        blocks.append(f'      <div class="note note-warn" style="margin-top:18px"><b>عن كتب بكالوريا</b>{g["books_note"]}</div>')
    if g["core"]:
        head = ('<div class="section-head" style="margin-top:26px"><h2 style="font-size:17px">مواد أساسية لكل الطلبة</h2></div>'
                if g["tracks"] else "")
        blocks.append(f"""{head}
      <div class="subjects">
{chr(10).join(subject_card(g, s) for s in g['core'])}
      </div>""")

    if g["tracks"]:
        tcards = []
        for t in g["tracks"]:
            done = sum(1 for s in t["subjects"] if is_complete(sid(g, s)))
            wip = sum(1 for s in t["subjects"] if has_content(sid(g, s)) and not is_complete(sid(g, s)))
            if done:
                badge = f'<span class="tag tag-ready">{"المادتين جاهزة" if done == len(t["subjects"]) and done == 2 else ar(done) + " مواد جاهزة"}</span>'
            elif wip:
                badge = f'<span class="tag tag-wip">{ar(wip)} مواد قيد الإنشاء</span>'
            else:
                badge = '<span class="tag tag-soon">قريبًا</span>'
            tcards.append(f"""      <a class="track-card" href="{g['id']}-track-{t['id']}.html">
        <span class="track-body">
          <strong>{t['name']}</strong>
          <span>{t['desc']}</span>
          {badge}
        </span>
        <span class="grade-arrow">‹</span>
      </a>""")
        blocks.append(f"""      <div class="section-head" style="margin-top:30px">
        <h2>اختار مسارك</h2>
        <p>كل مسار فيه مادتين تخصصيتين، وانت بتختار واحدة منهم.</p>
      </div>
      <div class="tracks">
{chr(10).join(tcards)}
      </div>""")

    if g.get("elective"):
        def _cell(items):
            return ' <span class="sep">/</span> '.join(
                f'<a href="{sid(g, s)}.html">{s[1]}</a>' for s in items)
        rows = "".join(
            f"""          <tr><td><strong>{t['name']}</strong></td>"""
            + f"""<td>{_cell(t["subjects"][:1])}</td>"""
            + f"""<td>{_cell(t["subjects"][1:])}</td>"""
            + "</tr>\n"
            for t in g["tracks"])
        blocks.append(f"""      <div class="section-head" style="margin-top:30px" id="optional">
        <h2>المادة الاختيارية</h2>
        <p>{g['elective']}</p>
      </div>
      <div class="table-scroll">
        <table>
          <thead><tr><th>مسارك</th><th>الاختيار الأول</th><th>الاختيار التاني</th></tr></thead>
          <tbody>
{rows}          </tbody>
        </table>
      </div>""")

    if g.get("extra"):
        _et = g.get("extra_title", "مواد أساسية لكل الطلبة — خارج المجموع")
        _es = g.get("extra_sub", "لازم تنجح فيها، بس درجاتها مش بتتضاف للمجموع.")
        blocks.append(f"""      <div class="section-head" style="margin-top:30px">
        <h2 style="font-size:17px">{_et}</h2>
        <p>{_es}</p>
      </div>
      <div class="subjects">
{chr(10).join(subject_card(g, s) for s in g['extra'])}
      </div>""")

    body = f"""
<div class="wrap">
  <nav class="crumbs"><a href="index.html">الرئيسية</a><span>/</span>{g['name']}</nav>
  <div class="page-head" style="--c1:{g['c1']};--c2:{g['c2']}">
    <span class="stage">{g['stage']}</span>
    <h1>{g['name']}</h1>
    <p>{g['note']}</p>
    <div class="chips"><span class="chip">{g['sub']}</span><span class="chip">آخر تحديث: {UPDATED}</span></div>
  </div>
</div>
<section class="section" style="padding-top:0">
  <div class="wrap">
{chr(10).join(blocks)}
    <div class="note note-tip" style="margin-top:26px">
      <strong>ناقص مادة؟</strong>
      لو مدرستك بتدرس مادة مش موجودة هنا، أو مسارك مختلف، ابعت لنا اسمها ونضيفها.
    </div>
  </div>
</section>
"""
    write(f"{g['id']}.html", page(f"{g['name']} — ملخصاتي",
                                  f"مواد وملخصات {g['name']} مقسمة بالمادة والمسار، مع مراجعة سريعة وأسئلة.", body))


# ---------- track page ----------
def build_track(g, t):
    def _id(s):
        return (g.get("link_to") or {}).get(s[0]) or sid(g, s)

    core_links = "".join(
        f'<a class="chip" href="{_id(s)}.html">{s[1]}</a>' for s in g["core"])
    body = f"""
<div class="wrap">
  <nav class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><a href="{g['id']}.html">{g['name']}</a><span>/</span>{t['name']}</nav>
  <div class="page-head" style="--c1:{g['c1']};--c2:{g['c2']}">
    <span class="stage">{g['name']} — مسار</span>
    <h1>{t['name']}</h1>
    <p>{t['desc']}</p>
    <div class="chips"><span class="chip">مادتين تخصصيتين</span><span class="chip">آخر تحديث: {UPDATED}</span></div>
  </div>
</div>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="section-head">
      <h2>مواد المسار التخصصية</h2>
      <p>بتختار واحدة منهم في الامتحان، والاتنين موجودين هنا عشان تختار وأنت عارف.</p>
    </div>
    <div class="subjects">
{chr(10).join(subject_card(g, s, t['name']) for s in t['subjects'])}
    </div>
    <div class="section-head" style="margin-top:30px">
      <h2>ومعاهم المواد الأساسية</h2>
      <p>دي لكل الطلبة في كل المسارات، ودرجاتها بتتضاف للمجموع.</p>
    </div>
    <div class="chips" style="gap:8px">
      {core_links}
    </div>
    <div class="pager" style="margin-top:24px">
      <a href="{g['id']}.html"><small>رجوع</small><strong>كل مسارات {g['name']}</strong></a>
      <a href="index.html#grades"><small>الصفوف</small><strong>اختار صف تاني</strong></a>
    </div>
  </div>
</section>
"""
    write(f"{g['id']}-track-{t['id']}.html",
          page(f"{t['name']} — {g['name']} | ملخصاتي",
               f"مواد مسار {t['name']} في {g['name']} وملخصاتها.", body))


# ---------- subject pages ----------
def build_subject(g, s, track):
    i = sid(g, s)
    chips = f'<span class="chip">{g["name"]}</span><span class="chip">{s[1]}</span>'
    if track:
        chips += f'<span class="chip">{track}</span>'
    back = (f"{g['id']}-track-{next(t['id'] for t in g['tracks'] if t['name'] == track)}.html"
            if track else f"{g['id']}.html")
    back_label = f"مواد مسار {track}" if track else f"كل مواد {g['name']}"

    if has_content(i):
        content = (CONTENT / f"{i}.html").read_text(encoding="utf-8")
        global _COVERS
        cov = CONTENT / f"{i}.covers.json"
        _COVERS = json.loads(cov.read_text(encoding="utf-8")) if cov.exists() else {}
        article, lesson_nav = with_lessons(content, dict(grade=g["name"], subject=s[1], track=track, icon=ICONS.get(s[0], "📘"), c1=g["c1"], c2=g["c2"]))
        tdesc = "" if s[2].startswith("من كتاب الوزارة") else s[2]
        title = (f"{tdesc} — {s[1]} {g['name']} | ملخصاتي" if tdesc
                 else f"{s[1]} {g['name']} — ملخص من كتاب الوزارة | ملخصاتي")
        if len(s) > 3:
            title = s[3]
        desc = (f"ملخص {s[2]} لمادة {s[1]} — {g['name']}: شرح مبسط ونقط مهمة وأسئلة اختبر نفسك." if tdesc
                else f"شرح {s[1]} — {g['name']} من كتاب الوزارة: دروس الكتاب بالترتيب، شرح مبسط، أمثلة، وأسئلة اختبر نفسك.")
    else:
        lesson_nav = ""
        article = f"""
      <div class="note note-warn" style="margin-top:0">
        <strong>الصفحة دي لسه فاضية — وبنقولها بصراحة</strong>
        ملخص {s[1]} — {g['name']} لسه بيتكتب. مش هنحط كلام من عندنا ولا ملخص مضروب لمجرد إن الصفحة تبقى مليانة.
      </div>
      <h2><span class="n">١</span> إيه اللي هيكون فيها؟</h2>
      <ul>
        <li>ملخص كل درس في صفحة واحدة، بلغة بسيطة.</li>
        <li>النقط اللي بتتكرر في الامتحانات، محددة.</li>
        <li>أمثلة محلولة خطوة خطوة.</li>
        <li>أسئلة قصيرة في الآخر تختبر بيها نفسك.</li>
      </ul>
      <h2><span class="n">٢</span> عايزها الأول؟</h2>
      <p>لو المادة دي عندك امتحان قريب، قول لنا، ونبدأ بيها قبل غيرها.</p>
      <h2><span class="n">٣</span> ملاحظة</h2>
      <p>الملخصات اللي بتظهر على الموقع بتتكتب بمراجعة، وكل حاجة فيها محتاجة تأكيد بتتعلّم بـ«راجع مع مدرسك». الأفضل دايمًا إنك ترجع للكتاب المدرسي في التفاصيل النهائية.</p>
"""
        title = f"{s[1]} {g['name']} — قريبًا | ملخصاتي"
        desc = f"ملخص {s[1]} لـ{g['name']} بيتكتب دلوقتي، وهيظهر هنا أول ما يخلص."

    body = f"""
<div class="wrap">
  <nav class="crumbs"><a href="index.html">الرئيسية</a><span>/</span><a href="{g['id']}.html">{g['name']}</a><span>/</span>{s[1]}</nav>
  <div class="page-head" style="--c1:{g['c1']};--c2:{g['c2']}">
    <span class="stage">{s[1]}</span>
    <h1>{s[1] if 'src-line' in article else s[2]}</h1>
    <p class="term-line">الملخص ده على كتاب الترم الأول.</p>
    <div class="chips">{chips}<span class="chip">آخر تحديث: {UPDATED}</span></div>
  </div>
</div>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <article class="article{(' article-reader' if lesson_nav else '')}" id="top">
{lesson_nav and '<div class="lesson-wrap">' + lesson_nav + '<div class="lesson-body">'}
{article}
{lesson_nav and '</div></div>'}
    </article>
    <div class="pager">
      <a href="{back}"><small>رجوع</small><strong>{back_label}</strong></a>
      <a href="index.html#grades"><small>الصفوف</small><strong>اختار صف تاني</strong></a>
    </div>
  </div>
</section>
"""
    write(f"{i}.html", page(title, desc, body))



# ---------- planner ----------
PLAN_BODY = """
<div class="wrap">
  <nav class="crumbs"><a href="index.html">الرئيسية</a><span>/</span>نظّم يومك</nav>
  <div class="page-head" style="--c1:#0B1220;--c2:#334155">
    <span class="stage">أداة</span>
    <h1>نظّم يومك</h1>
    <div class="chips"><span class="chip">خطة مراجعة بسيطة</span><span class="chip">بتتحفظ على جهازك</span></div>
  </div>
</div>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <article class="article">
      <p>اكتب الدروس اللي عايز تذاكرها النهاردة والمدة اللي محتاجها لكل درس، والأداة هترتبهالك بالوقت من أول ما تبدأ.</p>
      <div class="note note-tip"><strong>نصيحة</strong>خلي المدة من ٢٥ لـ ٤٥ دقيقة للدرس، وبينهم راحة ٥ أو ١٠ دقايق. المراجعة على فترات أقوى من مرة واحدة طويلة.</div>

      <h2 id="sec-1"><span class="n">١</span> إعدادات اليوم</h2>
      <div class="plan-setup">
        <label>هتبدأ الساعة
          <input type="time" id="planStart" value="18:00">
        </label>
        <label>راحة بين الدروس (دقايق)
          <input type="number" id="planBreak" value="10" min="0" max="60" step="5">
        </label>
      </div>

      <h2 id="sec-2"><span class="n">٢</span> ضيف درس</h2>
      <div class="plan-add">
        <input type="text" id="planTitle" placeholder="مثال: رياضيات — الدرس التاني" maxlength="80">
        <select id="planMins">
          <option value="20">٢٠ دقيقة</option>
          <option value="30" selected>٣٠ دقيقة</option>
          <option value="45">٤٥ دقيقة</option>
          <option value="60">ساعة</option>
          <option value="90">ساعة ونص</option>
        </select>
        <button type="button" class="btn btn-primary" id="planAdd">ضيف</button>
      </div>

      <h2 id="sec-3"><span class="n">٣</span> خطة اليوم</h2>
      <div id="planList" class="plan-list"></div>
      <p class="plan-total" id="planTotal"></p>
      <div class="plan-actions">
        <button type="button" class="btn btn-ghost" id="planClear">امسح الخطة</button>
      </div>
      <div class="note note-warn"><strong>خد بالك</strong>الخطة بتتحفظ في المتصفح على جهازك بس، فلو مسحت بيانات المتصفح أو فتحت من جهاز تاني مش هتلاقيها.</div>
    </article>
  </div>
</section>
<script>
(function(){
  var KEY='mlk_plan_v1';
  var items=[];
  try{ items=JSON.parse(localStorage.getItem(KEY)||'[]')||[]; }catch(e){ items=[]; }
  var startEl=document.getElementById('planStart');
  var brkEl=document.getElementById('planBreak');
  var titleEl=document.getElementById('planTitle');
  var minsEl=document.getElementById('planMins');
  var listEl=document.getElementById('planList');
  var totalEl=document.getElementById('planTotal');

  var cfg={};
  try{ cfg=JSON.parse(localStorage.getItem(KEY+'_cfg')||'{}')||{}; }catch(e){ cfg={}; }
  if(cfg.start) startEl.value=cfg.start;
  if(typeof cfg.brk==='number') brkEl.value=cfg.brk;

  function save(){
    try{
      localStorage.setItem(KEY, JSON.stringify(items));
      localStorage.setItem(KEY+'_cfg', JSON.stringify({start:startEl.value, brk:Number(brkEl.value)||0}));
    }catch(e){}
  }
  function toMin(t){ var p=(t||'18:00').split(':'); return (Number(p[0])||0)*60+(Number(p[1])||0); }
  function fmt(m){ m=((m%1440)+1440)%1440; var h=Math.floor(m/60), mm=m%60; return (h<10?'0':'')+h+':'+(mm<10?'0':'')+mm; }
  function render(){
    listEl.innerHTML='';
    var t=toMin(startEl.value), brk=Number(brkEl.value)||0, total=0;
    if(!items.length){
      listEl.innerHTML='<p class="plan-empty">مفيش دروس في الخطة لسه. اكتب درس فوق واضغط «ضيف».</p>';
    }
    items.forEach(function(it,i){
      total+=it.m;
      var row=document.createElement('div');
      row.className='plan-row'+(it.d?' done':'');
      var time='<span class="plan-time">'+fmt(t)+' — '+fmt(t+it.m)+'</span>';
      var name='<span class="plan-name">'+it.t.replace(/[<>&]/g,'')+'</span>';
      var mins='<span class="plan-mins">'+it.m+' د</span>';
      var done=document.createElement('button');
      done.type='button'; done.className='plan-done'; done.textContent=it.d?'رجّع':'خلصت';
      done.onclick=function(){ it.d=!it.d; save(); render(); };
      var del=document.createElement('button');
      del.type='button'; del.className='plan-del'; del.textContent='حذف';
      del.onclick=function(){ items.splice(i,1); save(); render(); };
      row.innerHTML=time+name+mins;
      row.appendChild(done); row.appendChild(del);
      listEl.appendChild(row);
      t+=it.m+brk;
    });
    var left=items.filter(function(x){return !x.d;});
    totalEl.textContent = items.length
      ? 'المجموع: '+total+' دقيقة — هتخلص حوالي الساعة '+fmt(t-brk)+(left.length?(' · فاضل '+left.length+' درس'):' · خلصت كل حاجة 🎉')
      : '';
  }
  document.getElementById('planAdd').onclick=function(){
    var v=titleEl.value.trim();
    if(!v){ titleEl.focus(); return; }
    items.push({t:v, m:Number(minsEl.value)||30, d:false});
    titleEl.value=''; save(); render();
  };
  titleEl.addEventListener('keydown',function(e){ if(e.key==='Enter'){ e.preventDefault(); document.getElementById('planAdd').click(); } });
  startEl.addEventListener('change',function(){ save(); render(); });
  brkEl.addEventListener('change',function(){ save(); render(); });
  document.getElementById('planClear').onclick=function(){
    if(!items.length) return;
    if(confirm('تمسح كل الخطة؟')){ items=[]; save(); render(); }
  };
  render();
})();
</script>
"""


def build_plan():
    write("plan.html", page(
        "نظّم يومك — خطة مراجعة بسيطة | ملخصاتي",
        "أداة بسيطة تنظّم يوم المذاكرة: تكتب الدروس والمدة، وهي ترتبها بالوقت وتحفظها على جهازك.",
        PLAN_BODY))



# ---------- developer ----------
DEV_BODY = """
<div class="wrap">
  <nav class="crumbs"><a href="index.html">الرئيسية</a><span>/</span>عن الموقع</nav>
  <div class="page-head" style="--c1:#0B1220;--c2:#334155">
    <span class="stage">عن الموقع</span>
    <h1>أحمد رأفت</h1>
    <div class="chips"><span class="chip">مطوّر الموقع</span><span class="chip">طالب في تانية ثانوي</span></div>
  </div>
</div>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <article class="article">
      <div class="dev-hero">
        <img class="dev-photo" src="assets/img/dev-ahmed.jpg" alt="أحمد رأفت" width="128" height="128">
        <div class="dev-body">
          <p class="dev-name">أحمد رأفت</p>
          <p>طالب في تانية ثانوي، مهتم بالبرمجة وبناء المواقع. الموقع ده من بناء وتصميم وتحرير أحمد: الفكرة والتصميم وكتابة الملخصات كلها شغله.</p>
        </div>
      </div>

      <h2 id="sec-1"><span class="n">١</span> الموقع ده إيه</h2>
      <p>ملخصاتي موقع ملخصات ومراجعات لكل الصفوف، من أولى إعدادي لثالثة ثانوي. الهدف إن الطالب يفهم المادة في وقت أقل، بجمل قصيرة وأمثلة محلولة وأسئلة يختبر بيها نفسه.</p>

      <h2 id="sec-2"><span class="n">٢</span> إزاي بتوصل التحديثات</h2>
      <p>أي مادة جديدة أو تعديل بينزل على الموقع أول ما يخلص، وبيتنشر كمان على قناة ملخصاتي على واتساب.</p>
      <p><a class="btn btn-primary" href="https://whatsapp.com/channel/0029VbE3Z30GE56nyLFzd93w" target="_blank" rel="noopener">قناة ملخصاتي على واتساب</a></p>

      <h2 id="sec-3"><span class="n">٣</span> ملاحظة أمانة</h2>
      <p>الملخصات دي للمراجعة السريعة، مش بديل عن الكتاب ولا عن شرح المدرس. وأي حاجة فيها اختلاف بين المدارس متعلّمة بـ«راجع مع مدرسك».</p>
      <p><a class="btn btn-ghost" href="index.html#grades">اختار صفك وابدأ</a></p>
    </article>
  </div>
</section>
"""


def build_dev():
    html = page(
        "عن الموقع — ملخصاتي",
        "عن موقع ملخصاتي: مين اللي بناه وإزاي بتوصل التحديثات، وملاحظة أمانة عن الملخصات.",
        DEV_BODY)
    for a, b in (('href="assets/', 'href="/assets/'),
                 ('src="assets/', 'src="/assets/'),
                 ('href="index.html', 'href="/index.html'),
                 ('href="plan.html"', 'href="/plan.html"'),
                 ('href="dev.html"', 'href="/dev/"'),
                 ('href="dev/"', 'href="/dev/"')):
        html = html.replace(a, b)
    (SITE / "dev").mkdir(exist_ok=True)
    (SITE / "dev" / "index.html").write_text(html, encoding="utf-8")
    write("dev.html", DEV_REDIRECT)


DEV_REDIRECT = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>عن الموقع | ملخصاتي</title>
<link rel="canonical" href="https://ahmedraafat555.github.io/dev/">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=/dev/">
<script>location.replace('/dev/');</script>
</head>
<body style="margin:0;font-family:'Cairo',system-ui,sans-serif;background:#F7F9FC;color:#0B1220;display:grid;place-items:center;min-height:100vh;text-align:center">
  <p style="font-size:15px;line-height:2">الصفحة نقلت مكانها.
    <a href="/dev/" style="color:#1D4ED8;font-weight:800">عن الموقع</a>
  </p>
</body>
</html>
"""


# ---------- ministry books ----------
BOOKS_MD = SITE.parent / "books.md"


def build_books():
    import re as _re
    txt = BOOKS_MD.read_text(encoding="utf-8")
    grades, cur = [], None
    for line in txt.splitlines():
        line = line.strip()
        if line.startswith("## "):
            title = line[3:].strip()
            name = title.split("—")[0].strip()
            meta = title.split("—")[1].strip() if "—" in title else ""
            cur = {"name": name, "meta": meta, "rows": []}
            grades.append(cur)
        elif line.startswith("|") and cur is not None:
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 3 or cells[0] in ("المادة", "---") or set(cells[0]) <= {"-"}:
                continue
            subj, size, url = cells[0], cells[1], cells[2]
            if not url.startswith("http"):
                continue
            low = url.lower()
            if low.endswith((".rar", ".zip", ".xlsx")):
                kind = "ملف مساعد"
            elif low.endswith(".pdf"):
                kind = "PDF"
            else:
                kind = "ملف"
            cur["rows"].append({"subj": subj, "size": size, "url": url, "kind": kind})

    blocks = []
    for i, g in enumerate(grades, 1):
        rows = []
        for r in g["rows"]:
            badge = ('<span class="bk-tag">مواد صوتية / ملف مساعد</span>'
                     if r["kind"] == "ملف مساعد" else "")
            size = f'<span class="bk-size">{r["size"]} ميجا</span>' if r["size"] and r["size"] != "0.0" else ""
            label = "افتح" if r["kind"] == "ملف مساعد" else "افتح الكتاب"
            rows.append(f"""        <div class="bk-row">
          <div class="bk-main"><strong>{r['subj']}</strong>{badge}{size}</div>
          <a class="bk-open" href="{r['url']}" target="_blank" rel="noopener">{label} ‹</a>
        </div>""")
        blocks.append(f"""      <h2 id="grade-{i}"><span class="n">{ar(i)}</span> {g['name']}</h2>
      <p class="bk-meta">{g['meta']}</p>
      <div class="bk-list">
{chr(10).join(rows)}
      </div>""")

    body = f"""
<div class="wrap">
  <nav class="crumbs"><a href="index.html">الرئيسية</a><span>/</span>كتب الوزارة</nav>
  <div class="page-head" style="--c1:#0B1220;--c2:#334155">
    <span class="stage">كتب الوزارة</span>
    <h1>كتب الوزارة — الفصل الدراسي الأول</h1>
    <div class="chips"><span class="chip">٢٠٢٦ / ٢٠٢٧</span><span class="chip">روابط رسمية</span></div>
  </div>
</div>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <article class="article">
      <p>دي كتب وزارة التربية والتعليم الرسمية للفصل الدراسي الأول ٢٠٢٦/٢٠٢٧، وكل كتاب بيفتح من سيرفر الوزارة نفسه مش من عندنا.</p>
      <div class="note note-tip"><strong>ملاحظة</strong>الكتب مش محمّلة على الموقع — دي لينكات مباشرة للمكتبة الإلكترونية للوزارة. لو لينك مفتحش، استخدم مكتبة الوزارة تحت.</div>
      <div class="note note-warn"><strong>الفصل الدراسي التاني</strong>كتب الترم التاني لسه الوزارة منشورتهاهوش على المكتبة. أول ما تنزل هنضيفها هنا.</div>
{chr(10).join(blocks)}
      <h2 id="lib"><span class="n">{ar(len(grades) + 1)}</span> لو اللينك مفتحش</h2>
      <p>دي صفحات مكتبة الوزارة الرسمية، وتقدر تختار منها الصف والكتاب:</p>
      <ul>
        <li><a href="https://studentbooks.moe.gov.eg/books/Books-Preparatory/" target="_blank" rel="noopener">مكتبة كتب المرحلة الإعدادية</a></li>
        <li><a href="https://studentbooks.moe.gov.eg/books/Books-sec/" target="_blank" rel="noopener">مكتبة كتب المرحلة الثانوية</a></li>
      </ul>
      <div class="note note-teacher"><strong>راجع مع مدرسك</strong>الكتب دي هي نسخة الوزارة، لكن المدرسة ممكن تحدد كتب أو مذكرات إضافية. اتأكد من المقرر الرسمي عندك.</div>
    </article>
  </div>
</section>
"""
    write("books.html", page(
        "كتب الوزارة ٢٠٢٦/٢٠٢٧ — الفصل الدراسي الأول | ملخصاتي",
        "روابط كتب وزارة التربية والتعليم الرسمية للفصل الدراسي الأول ٢٠٢٦/٢٠٢٧ لكل الصفوف، من المكتبة الإلكترونية للوزارة.",
        body))


# صفحات مش مربوطة بقائمة صف (ورقة أساسيات مثلًا) — بتتبني، ومش بتظهر ككارت
UNLISTED = [
    ("g2sb", ("lang-choice", "لغة أجنبية تانية", "اختيار تخصصي — ٦ حصص",
              "لغة أجنبية تانية — تانية ثانوي بكالوريا | ملخصاتي")),
    # صفحة البرمجة اتشالت من قائمة مواد g2s لما دخلت ICT، لكن كارت بكالوريا لسه بيوصّل لها
    ("g2s", ("programming", "برمجة وذكاء اصطناعي", "من كتاب الوزارة")),
]


def main():
    only = None
    argv = sys.argv[1:]
    if "--only" in argv:
        k = argv.index("--only")
        if k + 1 < len(argv):
            only = argv[k + 1].strip()
    css = SITE / "assets" / "css" / "style.css"
    txt = css.read_text(encoding="utf-8")
    marker = "/* ===== بوابة الاشتراك ====="
    if marker not in txt:
        css.write_text(txt + """
/* ===== بوابة الاشتراك ===== */
.gate{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;padding:18px;background:rgba(11,18,32,.74);backdrop-filter:blur(6px)}
.gate[hidden]{display:none}
.gate-card{width:100%;max-width:440px;background:#fff;border-radius:22px;padding:24px 20px 18px;box-shadow:0 30px 60px -20px rgba(0,0,0,.55);text-align:center}
.gate-card h2{margin:0 0 8px;font-size:20px;font-weight:800}
.gate-card p{margin:0 0 14px;font-size:13.5px;color:var(--muted);line-height:1.85}
.gate-links{display:grid;gap:8px;margin-bottom:14px}
.gate-btn{display:flex;align-items:center;justify-content:center;gap:8px;padding:12px;border-radius:14px;border:1px solid var(--line);font-weight:800;font-size:14px;color:var(--ink);background:#F8FAFF}
.gate-btn:hover{border-color:#C7D2FE;background:#EEF4FF}
.gate-btn svg{width:18px;height:18px;flex:0 0 18px}
.gate-open{width:100%}
.gate-note{font-size:11.5px;color:#94A3B8;margin:18px 4px 0;line-height:1.7}
""", encoding="utf-8")
    ORPHANS = {
        "g2s-accounting": ("accounting", "محاسبة", "شرح عام للمادة — مفيش كتاب وزارة منشور"),
        "g2s-business": ("business", "إدارة أعمال", "شرح عام للمادة — مفيش كتاب وزارة منشور"),
        "g2s-financial": ("financial", "ثقافة مالية", "شرح عام للمادة — مفيش كتاب وزارة منشور"),
    }
    g_by_id = {g["id"]: g for g in GRADES}
    if only:
        for g in GRADES:
            for s_, track in all_subjects(g):
                i = (g.get("link_to") or {}).get(s_[0]) or sid(g, s_)
                if i == only:
                    build_subject(g, s_, track)
                    print("built:", i)
                    return
        for gid, s_ in UNLISTED:
            if gid == only:
                build_subject(g_by_id[gid], s_, None)
                print("built:", gid)
                return
        raise SystemExit("no subject with id: " + only)
    for g in GRADES:
        for s, track in all_subjects(g):
            if s[0] in g.get("cards_only", []):
                # كارت «قريبًا» بس، مفيش صفحة وراه
                stale = SITE / f"{sid(g, s)}.html"
                if stale.exists():
                    stale.unlink()
                continue
            tgt = (g.get("link_to") or {}).get(s[0])
            if tgt:
                if tgt in ORPHANS:
                    owner = g_by_id[tgt.split("-")[0]]
                    build_subject(owner, ORPHANS[tgt], None)
                continue  # باقي الصفحات موجودة أصلًا في العام، مش بنعمل نسخة تانية
            build_subject(g, s, track)
        for t in g["tracks"]:
            build_track(g, t)
        build_grade(g)
    for gid, s in UNLISTED:
        build_subject(g_by_id[gid], s, None)
    build_home()
    build_plan()
    # build_books()  # مؤقتًا: المحتوى بيتحط في صفحات المواد نفسها
    sweep_stale_pages()
    print("done: pages =", len(list(SITE.glob("*.html"))))
    caret_gate()
    bidi_gate()
    digit_span_gate()
    filename_gate()
    visual_gate()
    wording_gate()


def visible_text(html):
    """النص اللي الطالب بيشوفه فعلاً: بره الكود والسكربت والتنسيق."""
    out = []
    stack = []
    for tok in TOKEN_RE.finditer(html):
        t = tok.group(0)
        if t.startswith("<"):
            name = re.match(r"</?\s*([A-Za-z0-9]+)", t)
            name = name.group(1).lower() if name else ""
            if t.startswith("</"):
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == name:
                        del stack[i:]
                        break
            elif not t.endswith("/>") and name not in ("br", "img", "hr", "meta", "link", "input"):
                stack.append((name, tag_guard(name, t)))
            continue
        if not any(g for _, g in stack):
            out.append(t)
    return "".join(out)


def caret_gate():
    """ممنوع أي ^ يوصل للطالب: أي علامة تدوين خطي فضلت في نص ظاهر = البناء يفشل."""
    bad = 0
    for f in sorted(SITE.glob("*.html")):
        txt = visible_text(f.read_text(encoding="utf-8"))
        for m in re.finditer(r"[^\n]{0,40}\^[^\n]{0,40}", txt):
            bad += 1
            print(f"CARET GATE FAIL {f.name}: {m.group(0).strip()!r}")
            if bad >= 10:
                break
    if bad:
        raise SystemExit(f"caret gate: {bad} visible caret(s); convert the notation or move it into code")


def visual_gate():
    """بوابة بصرية: كل رن dir="ltr" لازم يترسم بترتيبه المنطقي في متصفح حقيقي عند 390px.

    البوابة الساكنة بتعدّ اللي المُعزِل إنتجه؛ البوابة دي بتشوف اللي الطالب بيشوفه:
    بتقرأ مكان كل حرف جوه الرن وتقارن ترتيبه المرئي بترتيبه المنطقي.
    """
    import hashlib, json, os
    cache_path = SITE.parent / ".visual_cache.json"
    cache = {}
    if cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
    pages = [p for p in sorted(SITE.glob("*.html")) if 'dir="ltr"' in p.read_text(encoding="utf-8")]
    if not pages:
        return
    if os.environ.get("SKIP_VISUAL") == "1":
        print(f"visual gate: SKIPPED by SKIP_VISUAL ({len(pages)} page(s))")
        return
    force = os.environ.get("FORCE_VISUAL") == "1"
    digests = {p.name: hashlib.sha1(p.read_bytes()).hexdigest() for p in pages}
    todo = pages if force else [p for p in pages if cache.get(p.name) != digests[p.name]]
    print(f"visual gate: {len(pages)} page(s) with dir=ltr, {len(todo)} to check")
    if not todo:
        return
    pages = todo
    import concurrent.futures
    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(bidi_visual.check, [str(p) for p in pages]))
    for f, res in zip(pages, results):
        if res is None:
            bad.append((f.name, [{"text": "page did not run", "sample": {"visual": "", "logical": ""}}]))
        elif res:
            bad.append((f.name, res))
    for name, items in bad:
        print(f"VISUAL GATE FAIL {name}: {len(items)} reordered run(s)")
        for item in items[:3]:
            print(f"   {item['text']!r}")
            print(f"     visual : {item['sample']['visual']!r}")
            print(f"     logical: {item['sample']['logical']!r}")
    total = sum(len(i) for _, i in bad)
    if not total:
        for p in pages:
            cache[p.name] = digests[p.name]
        cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"visual gate: {len(pages)} page(s), {total} reordered run(s)")
    if total:
        raise SystemExit(f"visual gate: {total} dir=ltr run(s) render out of order; fix the isolator")


AR_LETTER = re.compile(r"[\u0621-\u064A\u0671-\u06D3\u06FA-\u06FF]")
LAT_LETTER = re.compile(r"[A-Za-z]")


def wording_gate():
    """بوابة صياغة: حرف عربي ملزوق برن لاتيني من غير فاصل.

    الواو الملزوقة بـ P بترسم «Pg»: الحرف صح، والترتيب صح، والقارئ بس هو اللي بيتلخبط.
    وبنعدّ كمان الواو الملزوقة برقم لاتيني («و3p»، «و4A») — الكيمياء لقت 14 حالة كده مش معدودة.
    مفيش فاحص حروف بيمسك الحالة دي، فبنطلعها للسيد البشري يقرر.
    """
    hits = 0
    pages = 0
    for f in sorted(SITE.glob("*.html")):
        pages += 1
        txt = visible_text(f.read_text(encoding="utf-8"))
        for m in re.finditer(r"(?<![\u0621-\u064A\u0671-\u06D3\u06FA-\u06FF])([\u0621-\u064A\u0671-\u06D3\u06FA-\u06FF])(?![\u0621-\u064A\u0671-\u06D3\u06FA-\u06FF])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])([\u0621-\u064A\u0671-\u06D3\u06FA-\u06FF])(?![\u0621-\u064A\u0671-\u06D3\u06FA-\u06FF])", txt):
            hits += 1
            a = max(0, m.start() - 30)
            ctx = re.sub(r"\s+", " ", txt[a:m.end() + 30]).strip()
            print(f"WORDING WARN {f.name}: {m.group(0)!r} in ...{ctx}...")
    print(f"wording gate: {pages} page(s), {hits} Arabic/Latin adjacency(ies) to review")
    if hits:
        print("wording gate: review only - these are not auto-fixed; a reader can misread the glued letter as Latin")


def filename_gate():
    """ملف أو مسار لاتيني فيه _ أو نقطة جوه جملة عربية من غير عزل = البناء يفشل.

    الحالة اللي كشفها السيد: naho_general_TR1_1sec.pdf اتقرأ naho_generaTR1_1sec.pdf.
    """
    bad = 0
    for f in sorted(SITE.glob("*.html")):
        h = f.read_text(encoding="utf-8")
        safe = 0
        for m in re.finditer(r"<[^>]+>|[^<]+", h):
            seg = m.group(0)
            if seg.startswith("<"):
                low = seg.lower()
                if low.startswith("<bdi") or "unicode-bidi:isolate" in low or "unicode-bidi: isolate" in low:
                    safe += 1
                elif low.startswith("</bdi") and safe:
                    safe -= 1
                elif low.startswith("</span") and safe:
                    safe -= 1
                continue
            if safe or not AR_LETTER.search(seg):
                continue
            for tm in FILE_TOK.finditer(seg):
                bad += 1
                if bad <= 12:
                    line = h[:m.start()].count("\n") + 1
                    print(f"FILENAME GATE FAIL {f.name}:{line} {tm.group(0)!r}")
    print(f"filename gate: {bad} Latin filename/path token(s) unisolated inside Arabic prose")
    if bad:
        raise SystemExit(f"filename gate: {bad} filename token(s) can lose a dot or underscore in bidi reordering")


def digit_span_gate():
    """بوابة: ممنوع dir="ltr" حوالين أرقام عربية-هندية — الأرقام بتتقلب جوه العزل."""
    bad = 0
    for f in sorted(SITE.glob("*.html")):
        h = f.read_text(encoding="utf-8")
        for m in re.finditer(r'<[a-zA-Z]+[^>]*dir="ltr"[^>]*>(.*?)</[a-zA-Z]+>', h, flags=re.S):
            plain = re.sub(r"<[^>]+>", "", m.group(1))
            if re.search(r"[\u0660-\u0669\u06F0-\u06F9]", plain):
                bad += 1
                line = h[:m.start()].count("\n") + 1
                print(f"DIGIT SPAN FAIL {f.name}:{line} {plain.strip()[:80]!r}")
    print(f"digit-span gate: {bad} dir=ltr element(s) carrying Arabic-Indic digits")
    if bad:
        raise SystemExit(f"digit-span gate: {bad} span(s) put Arabic-Indic digits inside an LTR isolate")


def bidi_gate():
    """بوابة: كل رياضة محتاجة عزل لازم تكون معزولة — بنعدّ اللي المُعزِل إنتجه، مش بنعيد تخمينه."""
    bad = 0
    runs = guarded = spans = 0
    for f in sorted(SITE.glob("*.html")):
        st = bidi_audit.scan(str(f))
        runs += st["runs"]
        guarded += st["guarded"]
        spans += st["isolate_spans"]
        if st["unguarded"]:
            bad += len(st["unguarded"])
            print(f"BIDI GATE FAIL {f.name}: {len(st['unguarded'])} unguarded of {st['runs']} runs")
            for line, lesson, tok, ctx in st["unguarded"][:5]:
                print(f"   {f.name}:{line} [{lesson}] {tok!r} <- {ctx!r}")
    print(f"bidi gate: {runs} maths run(s), {guarded} guarded, {spans} isolate span(s), {bad} unguarded")
    if bad:
        raise SystemExit(f"bidi gate: {bad} unguarded maths run(s); fix the content or the isolator")


if __name__ == "__main__":
    main()
