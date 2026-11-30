"""Verified Andhra Pradesh MeeSeva & civic desk guidance dataset.

CRITICAL ACCURACY RULE:
- Document requirements are sourced from official Andhra Pradesh MeeSeva / AP Govt / CDMA portals.
- Unverified fees, timelines, or bank/post-specific counter exceptions are explicitly marked
  as requiring confirmation rather than presented as fact.
"""

LAST_VERIFIED_DATE = "2026-11-29"

INSTITUTION_LABELS = {
    "meeseva": {
        "en": "MeeSeva Centre",
        "te": "మీసేవ కేంద్రం",
        "hi": "मीसेवा केंद्र",
    },
    "banks": {
        "en": "Banks",
        "te": "బ్యాంకులు",
        "hi": "बैंक",
    },
    "post-office": {
        "en": "Post Office",
        "te": "పోస్ట్ ఆఫీస్",
        "hi": "डाकघर",
    },
    "other-civic": {
        "en": "Other Civic Services",
        "te": "ఇతర పౌర సేవలు",
        "hi": "अन्य नागरिक सेवाएँ",
    },
}

AP_MEESEVA_SERVICES = {
    "birth-cert": {
        "id": "birth-cert",
        "institution": "meeseva",
        "official_source_url": "https://ap.meeseva.gov.in/",
        "secondary_source_url": "https://cdma.ap.gov.in/",
        "last_verified": LAST_VERIFIED_DATE,
        "keywords": [
            "birth",
            "janana",
            "janma",
            "janam",
            "born",
            "baby",
            "child certificate",
            "lrb",
            "lrbd",
            "non availability",
            "nac",
            "జనన",
            "పుట్టిన",
            "जन्म",
        ],
        "name": {
            "en": "Birth Certificate (AP MeeSeva / CDMA)",
            "te": "జనన ధృవీకరణ పత్రం (AP MeeSeva / CDMA)",
            "hi": "जन्म प्रमाण पत्र (AP MeeSeva / CDMA)",
        },
        "department": {
            "en": "Municipal Administration (CDMA) / Gram Panchayat & Revenue Dept (for Late Registration)",
            "te": "మునిసిపల్ అడ్మినిస్ట్రేషన్ (CDMA) / గ్రామ పంచాయతీ & రెవెన్యూ శాఖ",
            "hi": "नगर प्रशासन (CDMA) / ग्राम पंचायत एवं राजस्व विभाग",
        },
        "simple_explanation": {
            "en": (
                "In Andhra Pradesh, the documents needed depend on whether the birth was already "
                "registered within 1 year, needs Late Registration (delayed over 1 year), or requires "
                "a correction in an existing certificate."
            ),
            "te": (
                "ఆంధ్రప్రదేశ్‌లో జనన ధృవీకరణ పత్రానికి అవసరమైన పత్రాలు ఆ జననం 1 సంవత్సరంలోపు "
                "నమోదైందా, 1 ఏడాది దాటిన ఆలస్య నమోదు (Late Registration) చేయాలా, లేదా పాత పత్రంలో "
                "సవరణ చేయాలా అనే దానిపై ఆధారపడి ఉంటాయి."
            ),
            "hi": (
                "आंध्र प्रदेश में जन्म प्रमाण पत्र के लिए आवश्यक दस्तावेज़ इस बात पर निर्भर करते हैं कि "
                "जन्म 1 वर्ष के भीतर पहले से पंजीकृत है, 1 वर्ष से अधिक विलंबित पंजीकरण (Late Registration) "
                "करवाना है, या मौजूदा प्रमाण पत्र में सुधार करना है।"
            ),
        },
        "information_needed": {
            "en": [
                "Child's full name (or confirmation if adding name)",
                "Date of birth and exact place of birth (hospital name or home address)",
                "Mother's and Father's full names",
                "Whether the birth was reported within 21 days / 1 year or is over 1 year old",
                "Hospital discharge summary or ward/village registration details (if available)",
            ],
            "te": [
                "పిల్లల పూర్తి పేరు",
                "పుట్టిన తేదీ మరియు పుట్టిన ఖచ్చితమైన ప్రదేశం (ఆసుపత్రి పేరు లేదా ఇంటి చిరునామా)",
                "తల్లి మరియు తండ్రి పూర్తి పేర్లు",
                "జననం 21 రోజులు / 1 సంవత్సరంలోపు నమోదైందా లేదా 1 సంవత్సరం దాటిందా",
                "ఆసుపత్రి డిశ్చార్జ్ సారాంశం లేదా వార్డు/గ్రామ నమోదు వివరాలు (ఉంటే)",
            ],
            "hi": [
                "बच्चे का पूरा नाम",
                "जन्म तिथि और जन्म का सटीक स्थान (अस्पताल का नाम या घर का पता)",
                "माता और पिता के पूरे नाम",
                "क्या जन्म 21 दिन / 1 वर्ष के भीतर दर्ज हुआ था या 1 वर्ष से अधिक समय हो गया है",
                "अस्पताल डिस्चार्ज सारांश या वार्ड/ग्राम पंजीकरण विवरण (यदि उपलब्ध हो)",
            ],
        },
        "follow_up_questions": [
            {
                "id": "birth_case",
                "question": {
                    "en": "Which situation applies to your Birth Certificate request?",
                    "te": "మీ జనన ధృవీకరణ పత్రం అభ్యర్థనకు ఏ పరిస్థితి వర్తిస్తుంది?",
                    "hi": "आपके जन्म प्रमाण पत्र अनुरोध पर कौन-सी स्थिति लागू होती है?",
                },
                "options": [
                    {
                        "value": "registered",
                        "label": {
                            "en": "Already registered within 1 year (need copy/download)",
                            "te": "1 ఏడాది లోపు ఇప్పటికే నమోదైంది (కాపీ కావాలి)",
                            "hi": "1 वर्ष के भीतर पहले से पंजीकृत (प्रति चाहिए)",
                        },
                    },
                    {
                        "value": "late",
                        "label": {
                            "en": "Delayed over 1 year (Late Registration of Birth)",
                            "te": "1 సంవత్సరం దాటింది (ఆలస్య జనన నమోదు - LRB)",
                            "hi": "1 वर्ष से अधिक देरी (विलंबित जन्म पंजीकरण)",
                        },
                    },
                    {
                        "value": "correction",
                        "label": {
                            "en": "Correction in an existing Birth Certificate",
                            "te": "ఇప్పటికే ఉన్న జనన పత్రంలో పేరు/వివరాల సవరణ",
                            "hi": "मौजूदा जन्म प्रमाण पत्र में सुधार",
                        },
                    },
                ],
            },
            {
                "id": "area_type",
                "question": {
                    "en": "Where did the birth take place?",
                    "te": "జననం ఎక్కడ జరిగింది?",
                    "hi": "जन्म कहाँ हुआ था?",
                },
                "options": [
                    {
                        "value": "urban",
                        "label": {
                            "en": "Municipality / Municipal Corporation (Urban)",
                            "te": "మునిసిపాలిటీ / నగరపాలక సంస్థ (పట్టణ ప్రాంతం)",
                            "hi": "नगर पालिका / नगर निगम (शहरी क्षेत्र)",
                        },
                    },
                    {
                        "value": "rural",
                        "label": {
                            "en": "Gram Panchayat / Village (Rural)",
                            "te": "గ్రామ పంచాయతీ / గ్రామం (గ్రామీణ ప్రాంతం)",
                            "hi": "ग्राम पंचायत / गाँव (ग्रामीण क्षेत्र)",
                        },
                    },
                ],
            },
        ],
        "base_documents": [
            {
                "name": {
                    "en": "Filled AP MeeSeva Birth Certificate Application Form",
                    "te": "పూర్తి చేసిన AP MeeSeva జనన ధృవీకరణ దరఖాస్తు ఫారం",
                    "hi": "भरा हुआ AP MeeSeva जन्म प्रमाण पत्र आवेदन फॉर्म",
                },
                "note": {
                    "en": "Available at the MeeSeva / Grama-Ward Sachivalayam counter",
                    "te": "మీసేవ లేదా గ్రామ/వార్డు సచివాలయ కౌంటర్‌లో అందుబాటులో ఉంటుంది",
                    "hi": "मीसेवा या ग्राम/वार्ड सचिवालय काउंटर पर उपलब्ध है",
                },
                "status": "mandatory",
            }
        ],
        "conditional_documents": {
            "birth_case:registered": [
                {
                    "name": {
                        "en": "Birth Registration Number / Hospital Birth Report details",
                        "te": "జనన నమోదు సంఖ్య లేదా ఆసుపత్రి జనన నివేదిక వివరాలు",
                        "hi": "जन्म पंजीकरण संख्या या अस्पताल जन्म रिपोर्ट विवरण",
                    },
                    "note": {
                        "en": "Used to look up the already-registered municipal or panchayat record",
                        "te": "ఇప్పటికే నమోదైన రికార్డును కనుగొనడానికి అవసరం",
                        "hi": "पहले से दर्ज रिकॉर्ड खोजने के लिए आवश्यक",
                    },
                    "status": "recommended",
                }
            ],
            "birth_case:late": [
                {
                    "name": {
                        "en": "Non-Availability Certificate (NAC)",
                        "te": "నాన్-అవైలబిలిటీ సర్టిఫికెట్ (NAC)",
                        "hi": "अनुपलब्धता प्रमाण पत्र (NAC)",
                    },
                    "note": {
                        "en": "Issued by the concerned Gram Panchayat or Municipal office confirming no prior record exists",
                        "te": "సంబంధిత గ్రామ పంచాయతీ లేదా మునిసిపల్ కార్యాలయం జారీ చేస్తుంది",
                        "hi": "संबंधित ग्राम पंचायत या नगर पालिका द्वारा जारी कि पहले से कोई रिकॉर्ड नहीं है",
                    },
                    "status": "mandatory",
                },
                {
                    "name": {
                        "en": "Ration Card / Rice Card & Aadhaar Copy",
                        "te": "రేషన్ కార్డు / రైస్ కార్డు & ఆధార్ కాపీ",
                        "hi": "राशन कार्ड / राइस कार्ड व आधार की प्रति",
                    },
                    "note": {
                        "en": "Identity and family address proof",
                        "te": "గుర్తింపు మరియు కుటుంబ చిరునామా ఆధారం",
                        "hi": "पहचान और पारिवारिक पता प्रमाण",
                    },
                    "status": "mandatory",
                },
                {
                    "name": {
                        "en": "SSC Marks Memo / School Transfer Certificate (Age/Birth Proof)",
                        "te": "SSC మార్కుల మెమో / పాఠశాల TC (వయస్సు/జనన ఆధారం)",
                        "hi": "SSC अंकसूची / स्कूल टीसी (आयु/जन्म प्रमाण)",
                    },
                    "note": {
                        "en": "If applicant is school-going or an adult; otherwise hospital/immunization record",
                        "te": "పాఠశాల చదివిన వారికి; లేనిచో ఆసుపత్రి లేదా టీకా రికార్డు",
                        "hi": "स्कूल पढ़े आवेदक के लिए; अन्यथा अस्पताल/टीकाकरण रिकॉर्ड",
                    },
                    "status": "conditional",
                },
                {
                    "name": {
                        "en": "Self-Affidavit explaining delay in registration",
                        "te": "నమోదు ఆలస్యానికి కారణం వివరిస్తూ సెల్ఫ్ అఫిడవిట్",
                        "hi": "पंजीकरण में देरी का कारण बताते हुए स्व-शपथ पत्र",
                    },
                    "note": {
                        "en": "Signed by parent or applicant for RDO/Revenue review",
                        "te": "తల్లిదండ్రులు లేదా దరఖాస్తుదారు సంతకంతో (RDO పరిశీలన కోసం)",
                        "hi": "माता-पिता या आवेदक द्वारा हस्ताक्षरित (RDO समीक्षा हेतु)",
                    },
                    "status": "mandatory",
                },
            ],
            "birth_case:correction": [
                {
                    "name": {
                        "en": "Original Birth Certificate previously issued",
                        "te": "ఇంతకుముందు జారీ చేసిన అసలు జనన ధృవీకరణ పత్రం",
                        "hi": "पहले से जारी मूल जन्म प्रमाण पत्र",
                    },
                    "note": {
                        "en": "Must be submitted/verified for correction entries",
                        "te": "సవరణ కోసం సమర్పించాల్సి ఉంటుంది",
                        "hi": "सुधार हेतु प्रस्तुत करना आवश्यक है",
                    },
                    "status": "mandatory",
                },
                {
                    "name": {
                        "en": "Notary Affidavit & Parent Declaration (Gazetted Officer verification where applicable)",
                        "te": "నోటరీ అఫిడవిట్ & తల్లిదండ్రుల డిక్లరేషన్",
                        "hi": "नोटरी शपथ पत्र व अभिभावक घोषणा पत्र",
                    },
                    "note": {
                        "en": "Confirm exact stamp-paper & gazetted attestation format at local MeeSeva/CDMA desk",
                        "te": "స్టాంప్ పేపర్ మరియు గెజిటెడ్ ధృవీకరణ వివరాలను కౌంటర్‌లో నిర్ధారించుకోండి",
                        "hi": "स्टाम्प पेपर व राजपत्रित सत्यापन प्रारूप की पुष्टि स्थानीय काउंटर पर करें",
                    },
                    "status": "requires_confirmation",
                },
                {
                    "name": {
                        "en": "Supporting Documentary Proof (Hospital record / SSC Memo / Aadhaar / Ration Card)",
                        "te": "సవరణకు మద్దతు పత్రాలు (ఆసుపత్రి రికార్డు / SSC మెమో / ఆధార్)",
                        "hi": "सुधार के समर्थन में दस्तावेज़ (अस्पताल रिकॉर्ड / SSC मेमो / आधार)",
                    },
                    "note": {
                        "en": "Evidence showing the correct spelling, date, or parent details",
                        "te": "సరైన పేరు లేదా తేదీని నిరూపించే పత్రాలు",
                        "hi": "सही नाम या जन्म तिथि दर्शाने वाले प्रमाण",
                    },
                    "status": "mandatory",
                },
            ],
            "area_type:urban": [
                {
                    "name": {
                        "en": "Municipal Ward / CDMA Birth Record Reference (if urban)",
                        "te": "మునిసిపల్ వార్డు / CDMA జనన రికార్డు వివరాలు",
                        "hi": "नगर निगम वार्ड / CDMA जन्म रिकॉर्ड संदर्भ",
                    },
                    "note": {
                        "en": "Urban records are handled via CDMA (cdma.ap.gov.in) / Ward Sachivalayam",
                        "te": "పట్టణ రికార్డులు CDMA / వార్డు సచివాలయం ద్వారా ప్రాసెస్ అవుతాయి",
                        "hi": "शहरी रिकॉर्ड CDMA / वार्ड सचिवालय के माध्यम से संचालित होते हैं",
                    },
                    "status": "recommended",
                }
            ],
            "area_type:rural": [
                {
                    "name": {
                        "en": "Gram Panchayat / Village Secretariat Birth Register Reference",
                        "te": "గ్రామ పంచాయతీ / గ్రామ సచివాలయ జనన రిజిస్టర్ వివరాలు",
                        "hi": "ग्राम पंचायत / ग्राम सचिवालय जन्म रजिस्टर संदर्भ",
                    },
                    "note": {
                        "en": "Rural birth registrations are verified by the Panchayat Secretary / Grama Sachivalayam",
                        "te": "గ్రామీణ నమోదు పంచాయతీ కార్యదర్శి ద్వారా పరిశీలించబడుతుంది",
                        "hi": "ग्रामीण पंजीकरण की जाँच पंचायत सचिव द्वारा की जाती है",
                    },
                    "status": "recommended",
                }
            ],
        },
        "official_steps": {
            "en": [
                "Verify whether the birth was registered within 21 days/1 year or needs Late Registration.",
                "Carry the checklist documents to your nearest AP MeeSeva Centre or Grama/Ward Sachivalayam (or log in to ap.meeseva.gov.in / cdma.ap.gov.in).",
                "Submit the application form, upload/hand over supporting proofs, and pay the applicable portal fee.",
                "Collect the MeeSeva Application/Transaction Number to track status until digital issuance.",
            ],
            "te": [
                "జననం 21 రోజులు / 1 సంవత్సరంలోపు నమోదైందా లేదా ఆలస్య నమోదు అవసరమా ముందుగా నిర్ధారించుకోండి.",
                "పత్రాలతో సమీప AP MeeSeva కేంద్రం లేదా గ్రామ/వార్డు సచివాలయానికి వెళ్ళండి (లేదా ap.meeseva.gov.in / cdma.ap.gov.in).",
                "దరఖాస్తును సమర్పించి, ఆధారాలను అప్‌లోడ్ చేసి నిర్ధారిత ఫీజు చెల్లించండి.",
                "దరఖాస్తు స్థితిని ట్రాక్ చేయడానికి MeeSeva రసీదు నంబర్‌ను భద్రపరచుకోండి.",
            ],
            "hi": [
                "सुनिश्चित करें कि जन्म 21 दिन/1 वर्ष के भीतर दर्ज हुआ था या विलंबित पंजीकरण की आवश्यकता है।",
                "दस्तावेज़ लेकर नजदीकी AP MeeSeva केंद्र या ग्राम/वार्ड सचिवालय जाएँ (या ap.meeseva.gov.in / cdma.ap.gov.in पर आवेदन करें)।",
                "आवेदन फॉर्म भरें, सहायक दस्तावेज़ संलग्न करें और निर्धारित शुल्क जमा करें।",
                "स्थिति ट्रैक करने के लिए MeeSeva आवेदन/रसीद संख्या संभालकर रखें।",
            ],
        },
        "fees_and_timeline_note": {
            "en": (
                "Standard statutory reporting window is within 21 days; registrations delayed over 1 year require "
                "Late Registration (Revenue/RDO approval). Exact MeeSeva user charges and turnaround days vary by case "
                "and require confirmation at your local MeeSeva / Sachivalayam counter or ap.meeseva.gov.in."
            ),
            "te": (
                "సాధారణ నిబంధన ప్రకారం 21 రోజుల్లో జనన నమోదు జరగాలి; 1 సంవత్సరం దాటితే ఆలస్య నమోదు (RDO ఆమోదం) అవసరం. "
                "ఖచ్చితమైన MeeSeva రుసుము మరియు జారీ సమయాన్ని మీ సమీప కేంద్రంలో లేదా ap.meeseva.gov.in లో నిర్ధారించుకోండి."
            ),
            "hi": (
                "नियमानुसार सामान्य जन्म पंजीकरण 21 दिनों में होता है; 1 वर्ष से अधिक देरी होने पर विलंबित पंजीकरण (RDO अनुमोदन) लगता है। "
                "सटीक MeeSeva शुल्क और समय-सीमा की पुष्टि अपने स्थानीय केंद्र या ap.meeseva.gov.in पर करें।"
            ),
        },
        "requires_confirmation": {
            "en": [
                "Exact MeeSeva service charge and copy fee (confirm at counter)",
                "Stamp paper denomination & Gazetted attestation requirement if applying for a certificate correction",
            ],
            "te": [
                "ఖచ్చితమైన MeeSeva సేవా రుసుము (కౌంటర్‌లో నిర్ధారించుకోండి)",
                "సవరణ దరఖాస్తుకు స్టాంప్ పేపర్ మరియు గెజిటెడ్ సంతకం నిబంధనలు",
            ],
            "hi": [
                "सटीक MeeSeva सेवा शुल्क (काउंटर पर पुष्टि करें)",
                "सुधार आवेदन होने पर स्टाम्प पेपर मूल्य और राजपत्रित सत्यापन आवश्यकता",
            ],
        },
    },
    "income-cert": {
        "id": "income-cert",
        "institution": "meeseva",
        "official_source_url": "https://ap.meeseva.gov.in/",
        "last_verified": LAST_VERIFIED_DATE,
        "keywords": [
            "income",
            "aadaaya",
            "aadaayam",
            "aay",
            "salary",
            "annual income",
            "scholarship",
            "fee reimbursement",
            "jnanabhumi",
            "ఆదాయ",
            "ఆదాయం",
            "आय",
        ],
        "name": {
            "en": "Income Certificate (AP MeeSeva)",
            "te": "ఆదాయ ధృవీకరణ పత్రం (AP MeeSeva)",
            "hi": "आय प्रमाण पत्र (AP MeeSeva)",
        },
        "department": {
            "en": "Revenue Department (Tahsildar / MRO via Grama-Ward Sachivalayam / MeeSeva)",
            "te": "రెవెన్యూ శాఖ (తహసీల్దార్ / MRO — గ్రామ/వార్డు సచివాలయం / మీసేవ)",
            "hi": "राजस्व विभाग (तहसीलदार / MRO — ग्राम/वार्ड सचिवालय / मीसेवा)",
        },
        "simple_explanation": {
            "en": (
                "An Income Certificate records your family's annual income from all sources and is issued "
                "by the Mandal Revenue Officer (Tahsildar) after local verification."
            ),
            "te": (
                "ఆదాయ ధృవీకరణ పత్రం మీ కుటుంబ వార్షిక ఆదాయాన్ని అన్ని వనరుల నుండి నమోదు చేస్తుంది. "
                "స్థానిక పరిశీలన తర్వాత తహసీల్దార్ (MRO) దీనిని జారీ చేస్తారు."
            ),
            "hi": (
                "आय प्रमाण पत्र आपके परिवार की सभी स्रोतों से वार्षिक आय को दर्ज करता है और स्थानीय "
                "सत्यापन के बाद मंडल राजस्व अधिकारी (तहसीलदार) द्वारा जारी किया जाता है।"
            ),
        },
        "information_needed": {
            "en": [
                "Applicant's full name, Aadhaar number, and mobile number",
                "Parent / Spouse name and household member details",
                "Total annual family income from all sources (salary, agriculture, business, etc.)",
                "Purpose of the certificate (e.g., scholarship, fee reimbursement, welfare scheme)",
                "Residential address with Mandal, Village/Ward, and PIN code",
            ],
            "te": [
                "దరఖాస్తుదారు పూర్తి పేరు, ఆధార్ నంబర్ మరియు మొబైల్ నంబర్",
                "తల్లిదండ్రులు / జీవిత భాగస్వామి పేరు మరియు కుటుంబ వివరాలు",
                "అన్ని వనరుల నుండి మొత్తం వార్షిక కుటుంబ ఆదాయం",
                "ధృవీకరణ పత్రం అవసరం (స్కాలర్‌షిప్, ఫీజు రీయింబర్స్‌మెంట్ మొదలైనవి)",
                "మండలం, గ్రామం/వార్డు మరియు పిన్ కోడ్‌తో నివాస చిరునామా",
            ],
            "hi": [
                "आवेदक का पूरा नाम, आधार संख्या और मोबाइल नंबर",
                "माता-पिता / जीवनसाथी का नाम व परिवार विवरण",
                "सभी स्रोतों से कुल वार्षिक पारिवारिक आय",
                "प्रमाण पत्र का उद्देश्य (छात्रवृत्ति, शुल्क प्रतिपूर्ति आदि)",
                "मंडल, ग्राम/वार्ड और पिन कोड सहित पूरा पता",
            ],
        },
        "follow_up_questions": [
            {
                "id": "income_source",
                "question": {
                    "en": "What is your family's primary source of income?",
                    "te": "మీ కుటుంబ ప్రధాన ఆదాయ వనరు ఏమిటి?",
                    "hi": "आपके परिवार की आय का मुख्य स्रोत क्या है?",
                },
                "options": [
                    {
                        "value": "salaried",
                        "label": {
                            "en": "Salaried (Private or Government employee)",
                            "te": "ఉద్యోగం / జీతం (ప్రైవేట్ లేదా ప్రభుత్వ ఉద్యోగి)",
                            "hi": "वेतनभोगी (निजी या सरकारी कर्मचारी)",
                        },
                    },
                    {
                        "value": "agriculture",
                        "label": {
                            "en": "Agriculture / Farming",
                            "te": "వ్యవసాయం / రైతు",
                            "hi": "कृषि / खेती",
                        },
                    },
                    {
                        "value": "informal",
                        "label": {
                            "en": "Daily wage / Small business / Self-employed",
                            "te": "రోజువారీ కూలీ / చిన్న వ్యాపారం / స్వయం ఉపాధి",
                            "hi": "दैनिक मजदूरी / छोटा व्यवसाय / स्वरोज़गार",
                        },
                    },
                    {
                        "value": "taxpayer",
                        "label": {
                            "en": "Income Tax payer (ITR filed)",
                            "te": "ఆదాయపు పన్ను చెల్లింపుదారు (ITR)",
                            "hi": "आयकर दाता (ITR दाखिल)",
                        },
                    },
                ],
            },
            {
                "id": "has_ration_card",
                "question": {
                    "en": "Do you have an AP Rice Card / Ration Card?",
                    "te": "మీ వద్ద AP రైస్ కార్డు / రేషన్ కార్డు ఉందా?",
                    "hi": "क्या आपके पास AP राइस कार्ड / राशन कार्ड है?",
                },
                "options": [
                    {
                        "value": "yes",
                        "label": {
                            "en": "Yes, available",
                            "te": "అవును, ఉంది",
                            "hi": "हाँ, उपलब्ध है",
                        },
                    },
                    {
                        "value": "no",
                        "label": {
                            "en": "No / Not available",
                            "te": "లేదు",
                            "hi": "नहीं / उपलब्ध नहीं",
                        },
                    },
                ],
            },
        ],
        "base_documents": [
            {
                "name": {
                    "en": "Filled AP MeeSeva Income Certificate Application Form",
                    "te": "పూర్తి చేసిన AP MeeSeva ఆదాయ ధృవీకరణ దరఖాస్తు ఫారం",
                    "hi": "भरा हुआ AP MeeSeva आय प्रमाण पत्र आवेदन फॉर्म",
                },
                "note": {
                    "en": "Signed by applicant (or parent/guardian for minors)",
                    "te": "దరఖాస్తుదారు సంతకంతో (మైనర్లయితే తల్లిదండ్రుల సంతకం)",
                    "hi": "आवेदक द्वारा हस्ताक्षरित (नाबालिग होने पर अभिभावक)",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "Identity Proof (Aadhaar Card / Voter ID / PAN / Driving Licence)",
                    "te": "గుర్తింపు పత్రం (ఆధార్ కార్డు / ఓటర్ ఐడీ / పాన్)",
                    "hi": "पहचान प्रमाण (आधार कार्ड / वोटर आईडी / पैन)",
                },
                "note": {
                    "en": "Aadhaar of applicant and/or head of family",
                    "te": "దరఖాస్తుదారు మరియు/లేదా కుటుంబ పెద్ద ఆధార్",
                    "hi": "आवेदक व परिवार के मुखिया का आधार",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "Address Proof (Electricity Bill / Property Tax Receipt / Voter ID)",
                    "te": "చిరునామా ఆధారం (కరెంట్ బిల్లు / ఇంటి పన్ను రసీదు / ఓటర్ ఐడీ)",
                    "hi": "पता प्रमाण (बिजली बिल / संपत्ति कर रसीद / वोटर आईडी)",
                },
                "note": {
                    "en": "Any valid current residential proof",
                    "te": "ప్రస్తుత నివాస చిరునామాను చూపే పత్రం",
                    "hi": "वर्तमान निवास दर्शाने वाला मान्य प्रमाण",
                },
                "status": "mandatory",
            },
        ],
        "conditional_documents": {
            "has_ration_card:yes": [
                {
                    "name": {
                        "en": "Rice Card / Ration Card Copy",
                        "te": "రైస్ కార్డు / రేషన్ కార్డు కాపీ",
                        "hi": "राइस कार्ड / राशन कार्ड की प्रति",
                    },
                    "note": {
                        "en": "Helps verify household members and family income status",
                        "te": "కుటుంబ సభ్యులు మరియు ఆదాయ వివరాల పరిశీలనకు సహాయపడుతుంది",
                        "hi": "परिवार के सदस्यों व आय की पुष्टि में सहायक",
                    },
                    "status": "recommended",
                }
            ],
            "has_ration_card:no": [
                {
                    "name": {
                        "en": "Alternative Family / Identity & Address Proofs",
                        "te": "ప్రత్యామ్నాయ కుటుంబ గుర్తింపు & నివాస పత్రాలు",
                        "hi": "वैकल्पिक पारिवारिक पहचान व पता प्रमाण",
                    },
                    "note": {
                        "en": "Confirm with local VRO / Sachivalayam staff if Rice Card is unavailable",
                        "te": "రైస్ కార్డు లేనప్పుడు స్థానిక VRO / సచివాలయ సిబ్బందితో నిర్ధారించుకోండి",
                        "hi": "राइस कार्ड न होने पर स्थानीय VRO / सचिवालय कर्मचारी से पुष्टि करें",
                    },
                    "status": "requires_confirmation",
                }
            ],
            "income_source:salaried": [
                {
                    "name": {
                        "en": "Latest Salary Slips / Form 16 / DDO Salary Statement (for Govt employees)",
                        "te": "తాజా శాలరీ స్లిప్‌లు / ఫారం 16 / DDO జీత వివరాల పత్రం",
                        "hi": "नवीनतम वेतन पर्ची / फॉर्म 16 / DDO वेतन विवरण",
                    },
                    "note": {
                        "en": "Issued by employer or Drawing & Disbursing Officer",
                        "te": "యజమాని లేదా DDO ద్వారా జారీ చేయబడినది",
                        "hi": "नियोक्ता या DDO द्वारा जारी",
                    },
                    "status": "mandatory",
                }
            ],
            "income_source:agriculture": [
                {
                    "name": {
                        "en": "Land Passbook / Agricultural Income Details (VRO / Dept verification)",
                        "te": "భూమి పాస్‌బుక్ / వ్యవసాయ ఆదాయ వివరాలు (VRO పరిశీలన)",
                        "hi": "भूमि पासबुक / कृषि आय विवरण (VRO सत्यापन)",
                    },
                    "note": {
                        "en": "Agricultural officer/revenue field verification may apply; confirm local format",
                        "te": "స్థానిక రెవెన్యూ / వ్యవసాయ శాఖ పరిశీలన నియమాలను నిర్ధారించుకోండి",
                        "hi": "स्थानीय राजस्व/कृषि विभाग सत्यापन प्रारूप की पुष्टि करें",
                    },
                    "status": "requires_confirmation",
                }
            ],
            "income_source:informal": [
                {
                    "name": {
                        "en": "Signed Income Self-Declaration",
                        "te": "సంతకం చేసిన ఆదాయ స్వయం-ధృవీకరణ పత్రం (Self-Declaration)",
                        "hi": "हस्ताक्षरित आय स्व-घोषणा पत्र",
                    },
                    "note": {
                        "en": "Subject to VRO / Village-Ward Secretariat local field inquiry",
                        "te": "VRO / గ్రామ-వార్డు సచివాలయ విచారణకు లోబడి ఉంటుంది",
                        "hi": "VRO / ग्राम-वार्ड सचिवालय की स्थानीय जाँच के अधीन",
                    },
                    "status": "mandatory",
                }
            ],
            "income_source:taxpayer": [
                {
                    "name": {
                        "en": "Latest Income Tax Return (ITR) Acknowledgment Copy",
                        "te": "తాజా ఆదాయపు పన్ను రిటర్న్ (ITR) రసీదు కాపీ",
                        "hi": "नवीनतम आयकर रिटर्न (ITR) पावती की प्रति",
                    },
                    "note": {
                        "en": "Shows declared annual taxable income",
                        "te": "వార్షిక ఆదాయ వివరాల కోసం",
                        "hi": "घोषित वार्षिक आय के प्रमाण हेतु",
                    },
                    "status": "mandatory",
                }
            ],
        },
        "official_steps": {
            "en": [
                "Gather identity, address, Rice/Ration card (if any), and occupation-based income proof.",
                "Visit your nearest AP MeeSeva Centre / Grama-Ward Sachivalayam or apply via ap.meeseva.gov.in.",
                "Fill out the Revenue Department Income Certificate form and submit scanned/physical copies.",
                "Track application status with your MeeSeva Reference Number until Tahsildar (MRO) digital approval.",
            ],
            "te": [
                "గుర్తింపు, చిరునామా, రైస్ కార్డు (ఉంటే) మరియు వృత్తి ఆధారిత ఆదాయ పత్రాలను సిద్ధం చేసుకోండి.",
                "సమీప AP MeeSeva కేంద్రం / గ్రామ-వార్డు సచివాలయాన్ని సందర్శించండి లేదా ap.meeseva.gov.in ద్వారా దరఖాస్తు చేయండి.",
                "దరఖాస్తు ఫారం పూర్తి చేసి పత్రాలను సమర్పించండి.",
                "తహసీల్దార్ (MRO) డిజిటల్ ఆమోదం వచ్చేవరకు MeeSeva రసీదు నంబర్‌తో స్థితిని తనిఖీ చేయండి.",
            ],
            "hi": [
                "पहचान, पता, राइस/राशन कार्ड (यदि हो) और व्यवसाय आधारित आय प्रमाण एकत्र करें।",
                "नजदीकी AP MeeSeva केंद्र / ग्राम-वार्ड सचिवालय जाएँ या ap.meeseva.gov.in पर आवेदन करें।",
                "राजस्व विभाग का आय प्रमाण पत्र फॉर्म भरें और दस्तावेज़ जमा करें।",
                "तहसीलदार (MRO) की डिजिटल स्वीकृति तक MeeSeva संदर्भ संख्या से स्थिति ट्रैक करें।",
            ],
        },
        "fees_and_timeline_note": {
            "en": (
                "Exact MeeSeva portal service charge and processing timeline depend on local VRO/Tahsildar "
                "verification workload and require confirmation at your MeeSeva / Sachivalayam counter or ap.meeseva.gov.in."
            ),
            "te": (
                "ఖచ్చితమైన MeeSeva సేవా రుసుము మరియు జారీ సమయం స్థానిక VRO/MRO పరిశీలనపై ఆధారపడి ఉంటుంది; "
                "దయచేసి మీ సమీప కేంద్రంలో లేదా ap.meeseva.gov.in లో నిర్ధారించుకోండి."
            ),
            "hi": (
                "सटीक MeeSeva सेवा शुल्क और प्रक्रिया समय स्थानीय VRO/तहसीलदार सत्यापन पर निर्भर करता है; "
                "कृपया अपने स्थानीय केंद्र या ap.meeseva.gov.in पर इसकी पुष्टि करें।"
            ),
        },
        "requires_confirmation": {
            "en": [
                "Exact MeeSeva user fee and current Mandal processing timeline",
                "Any scholarship-specific validity period requirement (e.g., for Jnanabhumi)",
            ],
            "te": [
                "ఖచ్చితమైన MeeSeva రుసుము మరియు ప్రస్తుత మండల జారీ సమయం",
                "స్కాలర్‌షిప్ దరఖాస్తులకు అవసరమైన తాజా కాలపరిమితి నిబంధనలు",
            ],
            "hi": [
                "सटीक MeeSeva शुल्क और वर्तमान मंडल प्रक्रिया अवधि",
                "छात्रवृत्ति हेतु प्रमाण पत्र की नवीनतम वैधता अवधि नियम",
            ],
        },
    },
    "caste-cert": {
        "id": "caste-cert",
        "institution": "meeseva",
        "official_source_url": "https://ap.meeseva.gov.in/",
        "last_verified": LAST_VERIFIED_DATE,
        "keywords": [
            "caste",
            "community",
            "integrated",
            "kula",
            "kulam",
            "jaati",
            "jati",
            "sc",
            "st",
            "bc",
            "ebc",
            "nativity",
            "కుల",
            "కులం",
            "जाति",
        ],
        "name": {
            "en": "Caste / Integrated Certificate (Community, Nativity & DOB)",
            "te": "కుల / ఇంటిగ్రేటెడ్ ధృవీకరణ పత్రం (Caste, Nativity & DOB)",
            "hi": "जाति / एकीकृत प्रमाण पत्र (Caste, Nativity & DOB)",
        },
        "department": {
            "en": "Revenue Department (Tahsildar / MRO via AP MeeSeva / Sachivalayam)",
            "te": "రెవెన్యూ శాఖ (తహసీల్దార్ / MRO — AP మీసేవ / సచివాలయం)",
            "hi": "राजस्व विभाग (तहसीलदार / MRO — AP मीसेवा / सचिवालय)",
        },
        "simple_explanation": {
            "en": (
                "In Andhra Pradesh, a Caste Certificate is commonly issued as the Integrated Certificate "
                "(Community, Nativity, and Date of Birth) by the Revenue Department after verifying identity, "
                "school/birth records, and family community proof."
            ),
            "te": (
                "ఆంధ్రప్రదేశ్‌లో కుల ధృవీకరణ పత్రం సాధారణంగా ఇంటిగ్రేటెడ్ సర్టిఫికెట్ (కులం, స్థానికత & "
                "పుట్టిన తేదీ) రూపంలో రెవెన్యూ శాఖ ద్వారా జారీ చేయబడుతుంది."
            ),
            "hi": (
                "आंध्र प्रदेश में जाति प्रमाण पत्र सामान्यतः एकीकृत प्रमाण पत्र (समुदाय, मूल निवास और जन्म तिथि) "
                "के रूप में राजस्व विभाग द्वारा दस्तावेज़ सत्यापन के बाद जारी किया जाता है।"
            ),
        },
        "information_needed": {
            "en": [
                "Applicant's full name, Date of Birth, and Aadhaar number",
                "Father's / Mother's full name and caste/sub-caste category",
                "School study details (Classes 1 to 10) or local residence history",
                "Details of any existing Caste Certificate held by parents or siblings",
                "Present and native residential address (Mandal, Village/Ward)",
            ],
            "te": [
                "దరఖాస్తుదారు పూర్తి పేరు, పుట్టిన తేదీ మరియు ఆధార్ నంబర్",
                "తల్లిదండ్రుల పూర్తి పేర్లు మరియు కులం / ఉపకులం వివరాలు",
                "పాఠశాల విద్యా వివరాలు (1 నుండి 10వ తరగతి) లేదా స్థానిక నివాస వివరాలు",
                "తల్లిదండ్రులు లేదా తోబుట్టువులకు ఇప్పటికే ఉన్న కుల ధృవీకరణ పత్రం వివరాలు",
                "ప్రస్తుత మరియు స్వస్థల చిరునామా (మండలం, గ్రామం/వార్డు)",
            ],
            "hi": [
                "आवेदक का पूरा नाम, जन्म तिथि और आधार संख्या",
                "माता-पिता का पूरा नाम और जाति / उप-जाति श्रेणी",
                "विद्यालय अध्ययन विवरण (कक्षा 1 से 10) या स्थानीय निवास विवरण",
                "माता-पिता या भाई-बहन के पास मौजूद किसी पुराने जाति प्रमाण पत्र का विवरण",
                "वर्तमान और मूल निवास पता (मंडल, ग्राम/वार्ड)",
            ],
        },
        "follow_up_questions": [
            {
                "id": "applicant_type",
                "question": {
                    "en": "Is this application for a student / minor or an adult?",
                    "te": "ఈ దరఖాస్తు విద్యార్థి / మైనర్ కోసమా లేదా పెద్దవారి కోసమా?",
                    "hi": "यह आवेदन छात्र / नाबालिग के लिए है या वयस्क के लिए?",
                },
                "options": [
                    {
                        "value": "student",
                        "label": {
                            "en": "Student / Minor",
                            "te": "విద్యార్థి / మైనర్",
                            "hi": "छात्र / नाबालिग",
                        },
                    },
                    {
                        "value": "adult",
                        "label": {
                            "en": "Adult (Employment / Welfare / General)",
                            "te": "పెద్దవారు (ఉద్యోగం / సంక్షేమ పథకం / సాధారణ)",
                            "hi": "वयस्क (रोज़गार / कल्याण योजना / सामान्य)",
                        },
                    },
                ],
            },
            {
                "id": "family_caste_proof",
                "question": {
                    "en": "Does a parent or sibling already have a government-issued Caste Certificate?",
                    "te": "తల్లిదండ్రులు లేదా తోబుట్టువులలో ఎవరికైనా ప్రభుత్వ కుల ధృవీకరణ పత్రం ఉందా?",
                    "hi": "क्या माता-पिता या भाई-बहन के पास पहले से सरकारी जाति प्रमाण पत्र है?",
                },
                "options": [
                    {
                        "value": "yes",
                        "label": {
                            "en": "Yes, family member certificate is available",
                            "te": "అవును, కుటుంబ సభ్యుల సర్టిఫికెట్ ఉంది",
                            "hi": "हाँ, परिवार के सदस्य का प्रमाण पत्र उपलब्ध है",
                        },
                    },
                    {
                        "value": "no",
                        "label": {
                            "en": "No / Applying for the first time in family",
                            "te": "లేదు / కుటుంబంలో మొదటిసారి దరఖాస్తు చేస్తున్నాము",
                            "hi": "नहीं / परिवार में पहली बार आवेदन",
                        },
                    },
                ],
            },
        ],
        "base_documents": [
            {
                "name": {
                    "en": "Filled AP MeeSeva Integrated Certificate Application Form",
                    "te": "పూర్తి చేసిన AP MeeSeva ఇంటిగ్రేటెడ్ సర్టిఫికెట్ దరఖాస్తు ఫారం",
                    "hi": "भरा हुआ AP MeeSeva एकीकृत प्रमाण पत्र आवेदन फॉर्म",
                },
                "note": {
                    "en": "Signed by applicant (or parent/guardian if minor)",
                    "te": "దరఖాస్తుదారు లేదా మైనర్ అయితే తల్లిదండ్రుల సంతకంతో",
                    "hi": "आवेदक या नाबालिग होने पर अभिभावक द्वारा हस्ताक्षरित",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "Proof of Identity & Address (Aadhaar / Ration Card / Voter ID)",
                    "te": "గుర్తింపు & చిరునామా ఆధారం (ఆధార్ / రేషన్ కార్డు / ఓటర్ ఐడీ)",
                    "hi": "पहचान व पता प्रमाण (आधार / राशन कार्ड / वोटर आईडी)",
                },
                "note": {
                    "en": "Any valid government identity and residence document",
                    "te": "చెల్లుబాటు అయ్యే ప్రభుత్వ గుర్తింపు మరియు చిరునామా పత్రం",
                    "hi": "कोई मान्य सरकारी पहचान और निवास दस्तावेज़",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "Proof of Date of Birth (SSC Memo / Transfer Certificate / Birth Certificate)",
                    "te": "పుట్టిన తేదీ ఆధారం (SSC మెమో / TC / జనన ధృవీకరణ పత్రం)",
                    "hi": "जन्म तिथि प्रमाण (SSC मेमो / TC / जन्म प्रमाण पत्र)",
                },
                "note": {
                    "en": "Used for the Date of Birth component of the Integrated Certificate",
                    "te": "ఇంటిగ్రేటెడ్ సర్టిఫికెట్‌లో పుట్టిన తేదీ ధృవీకరణ కోసం",
                    "hi": "एकीकृत प्रमाण पत्र में जन्म तिथि सत्यापन हेतु",
                },
                "status": "mandatory",
            },
        ],
        "conditional_documents": {
            "applicant_type:student": [
                {
                    "name": {
                        "en": "School Bonafide / Study Certificates (Classes 1 to 10 or available years)",
                        "te": "పాఠశాల బోనాఫైడ్ / స్టడీ సర్టిఫికెట్లు (1 నుండి 10వ తరగతి వరకు)",
                        "hi": "स्कूल बोनाफाइड / अध्ययन प्रमाण पत्र (कक्षा 1 से 10 या उपलब्ध वर्ष)",
                    },
                    "note": {
                        "en": "Establishes nativity/study period and school community records",
                        "te": "స్థానికత మరియు పాఠశాల రికార్డుల ధృవీకరణ కోసం",
                        "hi": "मूल निवास और विद्यालय रिकॉर्ड सत्यापन हेतु",
                    },
                    "status": "mandatory",
                }
            ],
            "applicant_type:adult": [
                {
                    "name": {
                        "en": "Study Certificates (1st to 10th) or Local Residence / Nativity Proof",
                        "te": "స్టడీ సర్టిఫికెట్లు (1-10) లేదా స్థానిక నివాస ఆధారం",
                        "hi": "अध्ययन प्रमाण पत्र (1-10) या स्थानीय निवास प्रमाण",
                    },
                    "note": {
                        "en": "If school records are unavailable, confirm acceptable nativity proof at local MeeSeva/MRO desk",
                        "te": "పాఠశాల రికార్డులు లేకపోతే స్థానిక మీసేవ/MRO కార్యాలయంలో ప్రత్యామ్నాయ ఆధారాలను నిర్ధారించుకోండి",
                        "hi": "यदि स्कूल रिकॉर्ड उपलब्ध न हों तो स्थानीय मीसेवा/MRO डेस्क पर वैकल्पिक प्रमाण की पुष्टि करें",
                    },
                    "status": "conditional",
                }
            ],
            "family_caste_proof:yes": [
                {
                    "name": {
                        "en": "Caste Certificate Copy of Parent or Sibling",
                        "te": "తల్లిదండ్రులు లేదా తోబుట్టువుల కుల ధృవీకరణ పత్రం కాపీ",
                        "hi": "माता-पिता या भाई-बहन के जाति प्रमाण पत्र की प्रति",
                    },
                    "note": {
                        "en": "Significantly speeds up Revenue/VRO community verification",
                        "te": "రెవెన్యూ/VRO కుల పరిశీలనను వేగవంతం చేస్తుంది",
                        "hi": "राजस्व/VRO जाति सत्यापन को काफ़ी तेज़ करता है",
                    },
                    "status": "recommended",
                }
            ],
            "family_caste_proof:no": [
                {
                    "name": {
                        "en": "School Caste Slip / Local Survey Extract / Category Annexures (Schedule I-IV as applicable)",
                        "te": "పాఠశాల కుల రికార్డు / స్థానిక సర్వే ఆధారాలు (సంబంధిత షెడ్యూల్ పత్రాలు)",
                        "hi": "स्कूल जाति रिकॉर्ड / स्थानीय सर्वे प्रमाण / श्रेणी अनुलग्नक (यथा लागू)",
                    },
                    "note": {
                        "en": "First-time family applicants often undergo VRO field verification; confirm required annexure for SC/ST/BC/EBC at counter",
                        "te": "కుటుంబంలో మొదటిసారి దరఖాస్తు చేసేవారు VRO విచారణ మరియు SC/ST/BC/EBC అనుబంధ పత్రాల వివరాలను కౌంటర్‌లో నిర్ధారించుకోండి",
                        "hi": "पहली बार आवेदन पर VRO क्षेत्रीय सत्यापन होता है; SC/ST/BC/EBC अनुलग्नकों की पुष्टि काउंटर पर करें",
                    },
                    "status": "requires_confirmation",
                }
            ],
        },
        "official_steps": {
            "en": [
                "Collect identity/address proofs, DOB proof, study certificates, and any parent/sibling caste record.",
                "Apply at your nearest AP MeeSeva Centre / Grama-Ward Sachivalayam or through ap.meeseva.gov.in under Revenue Department -> Integrated Certificate.",
                "Complete VRO / Revenue Inspector field verification if requested.",
                "Track your application using the MeeSeva Reference Number and download once approved by the Tahsildar.",
            ],
            "te": [
                "గుర్తింపు, పుట్టిన తేదీ, స్టడీ సర్టిఫికెట్లు మరియు కుటుంబ కుల ఆధారాలను సేకరించండి.",
                "సమీప AP MeeSeva కేంద్రం / సచివాలయం లేదా ap.meeseva.gov.in లో ఇంటిగ్రేటెడ్ సర్టిఫికెట్ కోసం దరఖాస్తు చేయండి.",
                "అవసరమైతే VRO / రెవెన్యూ ఇన్స్పెక్టర్ పరిశీలన పూర్తి చేయండి.",
                "తహసీల్దార్ ఆమోదం తర్వాత MeeSeva రసీదు నంబర్‌తో పత్రాన్ని డౌన్‌లోడ్ చేసుకోండి.",
            ],
            "hi": [
                "पहचान/पता, जन्म तिथि, अध्ययन प्रमाण पत्र व परिवार का जाति प्रमाण एकत्र करें।",
                "नजदीकी AP MeeSeva केंद्र / सचिवालय या ap.meeseva.gov.in पर राजस्व विभाग के अंतर्गत एकीकृत प्रमाण पत्र के लिए आवेदन करें।",
                "आवश्यक होने पर VRO / राजस्व निरीक्षक का क्षेत्रीय सत्यापन पूरा कराएँ।",
                "तहसीलदार की स्वीकृति के बाद MeeSeva संदर्भ संख्या से प्रमाण पत्र डाउनलोड करें।",
            ],
        },
        "fees_and_timeline_note": {
            "en": (
                "Exact MeeSeva user fee and approval days depend on whether a prior family certificate exists "
                "and local Revenue verification schedules; confirm at your MeeSeva / Sachivalayam counter or ap.meeseva.gov.in."
            ),
            "te": (
                "ఖచ్చితమైన MeeSeva రుసుము మరియు మంజూరు సమయం కుటుంబ పాత సర్టిఫికెట్ మరియు రెవెన్యూ పరిశీలనపై "
                "ఆధారపడి ఉంటుంది; దయచేసి మీ కేంద్రంలో లేదా ap.meeseva.gov.in లో నిర్ధారించుకోండి."
            ),
            "hi": (
                "सटीक MeeSeva शुल्क और स्वीकृति समय परिवार के पुराने प्रमाण पत्र व स्थानीय राजस्व जाँच पर "
                "निर्भर करता है; कृपया अपने केंद्र या ap.meeseva.gov.in पर पुष्टि करें।"
            ),
        },
        "requires_confirmation": {
            "en": [
                "Category-specific annexures (SC/ST/BC/EBC) if no family member holds an earlier certificate",
                "Exact MeeSeva processing fee and current Mandal turnaround time",
            ],
            "te": [
                "కుటుంబంలో పాత సర్టిఫికెట్ లేకపోతే SC/ST/BC/EBC వర్గపు అనుబంధ పత్రాలు",
                "ఖచ్చితమైన MeeSeva రుసుము మరియు ప్రస్తుత మండల జారీ సమయం",
            ],
            "hi": [
                "यदि परिवार में पहले से प्रमाण पत्र नहीं है तो SC/ST/BC/EBC श्रेणी के विशिष्ट अनुलग्नक",
                "सटीक MeeSeva शुल्क और वर्तमान मंडल प्रक्रिया समय",
            ],
        },
    },
    "residence-cert": {
        "id": "residence-cert",
        "institution": "meeseva",
        "official_source_url": "https://ap.meeseva.gov.in/",
        "last_verified": LAST_VERIFIED_DATE,
        "keywords": [
            "residence",
            "nivaasa",
            "nivas",
            "niwas",
            "domicile",
            "local",
            "address certificate",
            "passport residence",
            "నివాస",
            "నివాసం",
            "निवास",
        ],
        "name": {
            "en": "Residence Certificate (AP MeeSeva)",
            "te": "నివాస ధృవీకరణ పత్రం (AP MeeSeva)",
            "hi": "निवास प्रमाण पत्र (AP MeeSeva)",
        },
        "department": {
            "en": "Revenue Department (Tahsildar / MRO via AP MeeSeva / Sachivalayam)",
            "te": "రెవెన్యూ శాఖ (తహసీల్దార్ / MRO — AP మీసేవ / సచివాలయం)",
            "hi": "राजस्व विभाग (तहसीलदार / MRO — AP मीसेवा / सचिवालय)",
        },
        "simple_explanation": {
            "en": (
                "A Residence Certificate proves your continuous residential stay in a village, town, or ward "
                "in Andhra Pradesh. AP MeeSeva offers both General and Passport-purpose Residence Certificates."
            ),
            "te": (
                "నివాస ధృవీకరణ పత్రం ఆంధ్రప్రదేశ్‌లోని ఒక గ్రామం, పట్టణం లేదా వార్డులో మీ నివాసాన్ని "
                "నిరూపిస్తుంది. AP MeeSeva లో సాధారణ (General) మరియు పాస్‌పోర్ట్ (Passport) రకాలు ఉంటాయి."
            ),
            "hi": (
                "निवास प्रमाण पत्र आंध्र प्रदेश के किसी गाँव, कस्बे या वार्ड में आपके निवास को प्रमाणित करता है। "
                "AP MeeSeva में सामान्य (General) और पासपोर्ट (Passport) उद्देश्य के दो प्रकार उपलब्ध हैं।"
            ),
        },
        "information_needed": {
            "en": [
                "Applicant's full name, Aadhaar number, and mobile number",
                "Purpose: General Residence Certificate or Passport-purpose Residence Certificate",
                "Complete current residential address (House No., Street, Village/Ward, Mandal, District)",
                "Duration of continuous residence at the current address",
            ],
            "te": [
                "దరఖాస్తుదారు పూర్తి పేరు, ఆధార్ నంబర్ మరియు మొబైల్ నంబర్",
                "అవసరం: సాధారణ నివాస పత్రమా లేదా పాస్‌పోర్ట్ కోసమా",
                "పూర్తి ప్రస్తుత నివాస చిరునామా (ఇంటి నంబర్, వీధి, గ్రామం/వార్డు, మండలం, జిల్లా)",
                "ప్రస్తుత చిరునామాలో నివసిస్తున్న కాలపరిమితి",
            ],
            "hi": [
                "आवेदक का पूरा नाम, आधार संख्या और मोबाइल नंबर",
                "उद्देश्य: सामान्य निवास प्रमाण पत्र या पासपोर्ट हेतु निवास प्रमाण पत्र",
                "पूरा वर्तमान पता (मकान नं., गली, ग्राम/वार्ड, मंडल, जिला)",
                "वर्तमान पते पर निवास की अवधि",
            ],
        },
        "follow_up_questions": [
            {
                "id": "residence_purpose",
                "question": {
                    "en": "Which type of Residence Certificate do you need?",
                    "te": "మీకు ఏ రకమైన నివాస ధృవీకరణ పత్రం అవసరం?",
                    "hi": "आपको किस प्रकार का निवास प्रमाण पत्र चाहिए?",
                },
                "options": [
                    {
                        "value": "general",
                        "label": {
                            "en": "General Residence Certificate",
                            "te": "సాధారణ నివాస ధృవీకరణ పత్రం (General)",
                            "hi": "सामान्य निवास प्रमाण पत्र (General)",
                        },
                    },
                    {
                        "value": "passport",
                        "label": {
                            "en": "Passport-purpose Residence Certificate",
                            "te": "పాస్‌పోర్ట్ కోసం నివాస ధృవీకరణ పత్రం (Passport)",
                            "hi": "पासपोर्ट हेतु निवास प्रमाण पत्र (Passport)",
                        },
                    },
                ],
            },
            {
                "id": "utility_proof",
                "question": {
                    "en": "Do you have a House Tax receipt, Electricity bill, or Landline bill for this address?",
                    "te": "ఈ చిరునామాకు ఇంటి పన్ను రసీదు, కరెంట్ బిల్లు లేదా టెలిఫోన్ బిల్లు ఉందా?",
                    "hi": "क्या इस पते का मकान कर रसीद, बिजली बिल या टेलीफोन बिल उपलब्ध है?",
                },
                "options": [
                    {
                        "value": "yes",
                        "label": {
                            "en": "Yes, utility / house tax bill is available",
                            "te": "అవును, బిల్లు / పన్ను రసీదు ఉంది",
                            "hi": "हाँ, बिल / टैक्स रसीद उपलब्ध है",
                        },
                    },
                    {
                        "value": "no",
                        "label": {
                            "en": "No (rented / other proof)",
                            "te": "లేదు (అద్దె ఇల్లు / ఇతర ఆధారం)",
                            "hi": "नहीं (किराए का घर / अन्य प्रमाण)",
                        },
                    },
                ],
            },
        ],
        "base_documents": [
            {
                "name": {
                    "en": "Filled AP MeeSeva Residence Certificate Application Form",
                    "te": "పూర్తి చేసిన AP MeeSeva నివాస ధృవీకరణ దరఖాస్తు ఫారం",
                    "hi": "भरा हुआ AP MeeSeva निवास प्रमाण पत्र आवेदन फॉर्म",
                },
                "note": {
                    "en": "Signed by the applicant",
                    "te": "దరఖాస్తుదారు సంతకంతో",
                    "hi": "आवेदक द्वारा हस्ताक्षरित",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "Identity Proof (any one: Aadhaar Card / Voter ID / Ration or Rice Card)",
                    "te": "గుర్తింపు పత్రం (ఏదైనా ఒకటి: ఆధార్ / ఓటర్ ఐడీ / రేషన్-రైస్ కార్డు)",
                    "hi": "पहचान प्रमाण (कोई एक: आधार कार्ड / वोटर आईडी / राशन-राइस कार्ड)",
                },
                "note": {
                    "en": "Valid government photo ID",
                    "te": "చెల్లుబాటు అయ్యే ప్రభుత్వ గుర్తింపు కార్డు",
                    "hi": "मान्य सरकारी पहचान पत्र",
                },
                "status": "mandatory",
            },
        ],
        "conditional_documents": {
            "residence_purpose:passport": [
                {
                    "name": {
                        "en": "Passport-size Photograph",
                        "te": "పాస్‌పోర్ట్ సైజు ఫోటో",
                        "hi": "पासपोर्ट आकार की फ़ोटो",
                    },
                    "note": {
                        "en": "Mandatory when applying for a Passport-purpose Residence Certificate",
                        "te": "పాస్‌పోర్ట్ నివాస ధృవీకరణ పత్రానికి తప్పనిసరి",
                        "hi": "पासपोर्ट हेतु निवास प्रमाण पत्र के लिए अनिवार्य",
                    },
                    "status": "mandatory",
                }
            ],
            "residence_purpose:general": [
                {
                    "name": {
                        "en": "Passport-size Photograph (if requested by local counter)",
                        "te": "పాస్‌పోర్ట్ సైజు ఫోటో (స్థానిక కౌంటర్‌లో అడిగితే)",
                        "hi": "पासपोर्ट फ़ोटो (स्थानीय काउंटर द्वारा माँगे जाने पर)",
                    },
                    "note": {
                        "en": "Optional for General format, mandatory only for Passport format",
                        "te": "సాధారణ దరఖాస్తుకు ఐచ్ఛికం; పాస్‌పోర్ట్ రకానికి మాత్రమే తప్పనిసరి",
                        "hi": "सामान्य प्रारूप में वैकल्पिक; केवल पासपोर्ट प्रारूप में अनिवार्य",
                    },
                    "status": "optional",
                }
            ],
            "utility_proof:yes": [
                {
                    "name": {
                        "en": "Address Proof (any one: House Tax Receipt / Latest Electricity Bill / Telephone Bill)",
                        "te": "నివాస ఆధారం (ఏదైనా ఒకటి: ఇంటి పన్ను రసీదు / కరెంట్ బిల్లు / టెలిఫోన్ బిల్లు)",
                        "hi": "पता प्रमाण (कोई एक: मकान कर रसीद / बिजली बिल / टेलीफोन बिल)",
                    },
                    "note": {
                        "en": "Matches the residential address entered on the form",
                        "te": "దరఖాస్తులోని చిరునామాతో సరిపోలాలి",
                        "hi": "आवेदन फॉर्म में लिखे पते से मेल खाना चाहिए",
                    },
                    "status": "mandatory",
                }
            ],
            "utility_proof:no": [
                {
                    "name": {
                        "en": "Alternative Address Proof (Rental agreement + landlord utility bill / VRO verification)",
                        "te": "ప్రత్యామ్నాయ చిరునామా ఆధారం (అద్దె ఒప్పందం / VRO స్థానిక విచారణ)",
                        "hi": "वैकल्पिक पता प्रमाण (किराया नामा + बिजली बिल / VRO सत्यापन)",
                    },
                    "note": {
                        "en": "Confirm accepted tenant address proof with your local MeeSeva / VRO before applying",
                        "te": "దరఖాస్తు చేసే ముందు స్థానిక మీసేవ / VRO తో ఆమోదించే పత్రాలను నిర్ధారించుకోండి",
                        "hi": "आवेदन से पहले स्थानीय मीसेवा / VRO से मान्य किरायेदार प्रमाण की पुष्टि करें",
                    },
                    "status": "requires_confirmation",
                }
            ],
        },
        "official_steps": {
            "en": [
                "Specify whether you need a General or Passport-purpose Residence Certificate.",
                "Carry your ID proof, address proof, and photograph (mandatory for Passport format) to AP MeeSeva / Grama-Ward Sachivalayam or apply via ap.meeseva.gov.in.",
                "Complete VRO / Tahsildar verification as scheduled.",
                "Download or collect the digitally signed Residence Certificate using your MeeSeva Reference Number.",
            ],
            "te": [
                "మీకు సాధారణ (General) లేదా పాస్‌పోర్ట్ నివాస ధృవీకరణ పత్రం కావాలా ఎంచుకోండి.",
                "గుర్తింపు పత్రం, నివాస బిల్లు మరియు ఫోటో (పాస్‌పోర్ట్ రకానికి తప్పనిసరి) తో AP MeeSeva / సచివాలయంలో దరఖాస్తు చేయండి.",
                "VRO / తహసీల్దార్ పరిశీలన పూర్తి చేయండి.",
                "ఆమోదం తర్వాత MeeSeva రసీదు నంబర్‌తో డిజిటల్ సంతకం చేసిన పత్రాన్ని పొందండి.",
            ],
            "hi": [
                "तय करें कि आपको सामान्य या पासपोर्ट उद्देश्य वाला निवास प्रमाण पत्र चाहिए।",
                "पहचान प्रमाण, पता प्रमाण व फ़ोटो (पासपोर्ट प्रारूप में अनिवार्य) के साथ AP MeeSeva / सचिवालय या ap.meeseva.gov.in पर आवेदन करें।",
                "आवश्यक होने पर VRO / तहसीलदार सत्यापन पूरा करें।",
                "स्वीकृति के बाद MeeSeva संदर्भ संख्या से डिजिटल हस्ताक्षरित प्रमाण पत्र प्राप्त करें।",
            ],
        },
        "fees_and_timeline_note": {
            "en": (
                "Exact MeeSeva service charge and local processing duration require confirmation at your "
                "MeeSeva / Grama-Ward Sachivalayam counter or ap.meeseva.gov.in."
            ),
            "te": (
                "ఖచ్చితమైన MeeSeva సేవా రుసుము మరియు జారీ సమయాన్ని మీ సమీప మీసేవ / సచివాలయ కౌంటర్‌లో "
                "లేదా ap.meeseva.gov.in లో నిర్ధారించుకోండి."
            ),
            "hi": (
                "सटीक MeeSeva सेवा शुल्क और प्रक्रिया समय की पुष्टि अपने स्थानीय मीसेवा / सचिवालय काउंटर "
                "या ap.meeseva.gov.in पर करें।"
            ),
        },
        "requires_confirmation": {
            "en": [
                "Exact MeeSeva portal fee and current Mandal processing timeline",
                "Acceptable proof if staying in rented accommodation without a bill in your name",
            ],
            "te": [
                "ఖచ్చితమైన MeeSeva రుసుము మరియు మండల జారీ సమయం",
                "అద్దె ఇంట్లో ఉండేవారికి ఆమోదించే ప్రత్యామ్నాయ చిరునామా పత్రం",
            ],
            "hi": [
                "सटीक MeeSeva शुल्क और मंडल प्रक्रिया अवधि",
                "किराए के मकान में रहने पर मान्य वैकल्पिक पता प्रमाण",
            ],
        },
    },
}

OTHER_INSTITUTION_GUIDANCE = {
    "banks": {
        "official_source_url": "https://www.rbi.org.in/",
        "name": {
            "en": "Bank Branch Document Guidance (General)",
            "te": "బ్యాంకు శాఖ పత్రాల మార్గదర్శకం (సాధారణం)",
            "hi": "बैंक शाखा दस्तावेज़ मार्गदर्शन (सामान्य)",
        },
        "simple_explanation": {
            "en": (
                "Exact forms and rules vary slightly across banks. Below is a general preparation guide; "
                "please confirm bank-specific forms and limits at your branch counter."
            ),
            "te": (
                "ప్రతి బ్యాంకులో ఫారాలు మరియు నియమాలు కొద్దిగా మారవచ్చు. కిందిది సాధారణ సిద్ధతా మార్గదర్శకం మాత్రమే; "
                "దయచేసి మీ బ్యాంకు శాఖలో నిర్ధారించుకోండి."
            ),
            "hi": (
                "प्रत्येक बैंक के फॉर्म और नियम थोड़े अलग हो सकते हैं। नीचे सामान्य तैयारी मार्गदर्शन दिया गया है; "
                "कृपया अपनी बैंक शाखा में बैंक-विशिष्ट नियमों की पुष्टि करें।"
            ),
        },
        "documents": [
            {
                "name": {
                    "en": "Original Aadhaar Card & PAN Card (for KYC / Re-KYC / high-value requests)",
                    "te": "అసలు ఆధార్ కార్డు & పాన్ కార్డు (KYC / Re-KYC కోసం)",
                    "hi": "मूल आधार कार्ड व पैन कार्ड (KYC / Re-KYC हेतु)",
                },
                "note": {
                    "en": "Carry originals plus self-attested photocopies",
                    "te": "అసలు పత్రాలతో పాటు స్వీయ-సంతకం చేసిన ఫోటోకాపీలు తీసుకెళ్ళండి",
                    "hi": "मूल प्रति के साथ स्व-सत्यापित फ़ोटोकॉपी साथ ले जाएँ",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "Bank Passbook & Registered Mobile Phone (for OTP / verification)",
                    "te": "బ్యాంక్ పాస్‌బుక్ & రిజిస్టర్డ్ మొబైల్ ఫోన్",
                    "hi": "बैंक पासबुक व पंजीकृत मोबाइल फ़ोन",
                },
                "note": {
                    "en": "Confirm specific branch forms (KYC, DA-1 nominee, NPCI DBT consent) at counter",
                    "te": "సంబంధిత బ్రాంచ్ ఫారాలను (KYC, DA-1, DBT) కౌంటర్‌లో నిర్ధారించుకోండి",
                    "hi": "संबंधित शाखा फॉर्म (KYC, DA-1, DBT) की पुष्टि काउंटर पर करें",
                },
                "status": "requires_confirmation",
            },
        ],
    },
    "post-office": {
        "official_source_url": "https://www.indiapost.gov.in/",
        "name": {
            "en": "Post Office Service Guidance (General)",
            "te": "పోస్ట్ ఆఫీస్ సేవా మార్గదర్శకం (సాధారణం)",
            "hi": "डाकघर सेवा मार्गदर्शन (सामान्य)",
        },
        "simple_explanation": {
            "en": (
                "For Post Office savings schemes, Aadhaar counters, or Speed Post, keep original ID/address proofs "
                "ready and confirm counter availability (especially for Aadhaar biometric slots) at your local Post Office."
            ),
            "te": (
                "పోస్ట్ ఆఫీస్ పొదుపు పథకాలు, ఆధార్ కౌంటర్ లేదా స్పీడ్ పోస్ట్ కోసం అసలు గుర్తింపు/చిరునామా పత్రాలను "
                "సిద్ధంగా ఉంచుకోండి మరియు స్థానిక పోస్ట్ ఆఫీసులో కౌంటర్ సమయాలను నిర్ధారించుకోండి."
            ),
            "hi": (
                "डाकघर बचत योजनाओं, आधार काउंटर या स्पीड पोस्ट के लिए मूल पहचान/पता दस्तावेज़ तैयार रखें "
                "और अपने स्थानीय डाकघर में काउंटर उपलब्धता की पुष्टि करें।"
            ),
        },
        "documents": [
            {
                "name": {
                    "en": "Original Aadhaar Card / Valid Govt Photo ID & Address Proof",
                    "te": "అసలు ఆధార్ కార్డు / ప్రభుత్వ గుర్తింపు & చిరునామా పత్రం",
                    "hi": "मूल आधार कार्ड / मान्य सरकारी पहचान व पता प्रमाण",
                },
                "note": {
                    "en": "Required for savings accounts, IPPB, and Aadhaar update counters",
                    "te": "పొదుపు ఖాతాలు, IPPB మరియు ఆధార్ నవీకరణ కౌంటర్లకు అవసరం",
                    "hi": "बचत खातों, IPPB व आधार अपडेट काउंटर के लिए आवश्यक",
                },
                "status": "mandatory",
            },
            {
                "name": {
                    "en": "PAN Card & Passport Photos (for Savings Schemes) / Birth Certificate (for SSY or Child Aadhaar)",
                    "te": "పాన్ కార్డు & ఫోటోలు / జనన ధృవీకరణ పత్రం (SSY లేదా పిల్లల ఆధార్ కోసం)",
                    "hi": "पैन कार्ड व फ़ोटो / जन्म प्रमाण पत्र (SSY या बाल आधार हेतु)",
                },
                "note": {
                    "en": "Confirm scheme-specific minimum deposit & Aadhaar slot availability at local Post Office",
                    "te": "పథకపు కనీస డిపాజిట్ మరియు ఆధార్ స్లాట్ వివరాలను పోస్ట్ ఆఫీసులో నిర్ధారించుకోండి",
                    "hi": "योजना-विशिष्ट न्यूनतम जमा व आधार स्लॉट की पुष्टि स्थानीय डाकघर में करें",
                },
                "status": "requires_confirmation",
            },
        ],
    },
    "other-civic": {
        "official_source_url": "https://ap.meeseva.gov.in/",
        "name": {
            "en": "Other Civic Services Guidance (General)",
            "te": "ఇతర పౌర సేవల మార్గదర్శకం (సాధారణం)",
            "hi": "अन्य नागरिक सेवा मार्गदर्शन (सामान्य)",
        },
        "simple_explanation": {
            "en": (
                "Civic services such as Ration Card updates, Voter ID (EPIC), municipal taxes, and utility "
                "connections are handled by different departments. Full AP MeeSeva verified checklists are currently "
                "live for Birth, Income, Caste, and Residence certificates."
            ),
            "te": (
                "రేషన్ కార్డు, ఓటర్ ఐడీ, మునిసిపల్ పన్ను మరియు నీటి కనెక్షన్ వంటి సేవలు వేర్వేరు విభాగాల ద్వారా "
                "నిర్వహించబడతాయి. ప్రస్తుతం AP MeeSeva జనన, ఆదాయ, కుల, నివాస ధృవీకరణ పత్రాలకు పూర్తి నిర్ధారిత "
                "చెక్‌లిస్టులు అందుబాటులో ఉన్నాయి."
            ),
            "hi": (
                "राशन कार्ड, वोटर आईडी, नगर कर और जल कनेक्शन जैसी सेवाएँ अलग-अलग विभागों द्वारा संचालित होती हैं। "
                "अभी AP MeeSeva के जन्म, आय, जाति और निवास प्रमाण पत्रों की पूर्ण सत्यापित सूची उपलब्ध है।"
            ),
        },
        "documents": [
            {
                "name": {
                    "en": "Aadhaar Card, Existing Service/Card Number (Ration/EPIC/PTIN) & Address Proof",
                    "te": "ఆధార్ కార్డు, ప్రస్తుత కార్డు/అసెస్‌మెంట్ నంబర్ & చిరునామా ఆధారం",
                    "hi": "आधार कार्ड, मौजूदा कार्ड/असेसमेंट नंबर व पता प्रमाण",
                },
                "note": {
                    "en": "Department-specific forms and fees must be confirmed at the concerned civic counter",
                    "te": "సంబంధిత విభాగపు ఫారాలు మరియు రుసుములను కౌంటర్‌లో నిర్ధారించుకోండి",
                    "hi": "विभाग-विशिष्ट फॉर्म और शुल्क की पुष्टि संबंधित नागरिक काउंटर पर करें",
                },
                "status": "requires_confirmation",
            }
        ],
    },
}
