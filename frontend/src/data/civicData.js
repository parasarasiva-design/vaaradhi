export const LANGUAGES = [
  { code: 'en', label: 'English', nativeLabel: 'English', speechLang: 'en-IN' },
  { code: 'te', label: 'Telugu', nativeLabel: 'తెలుగు', speechLang: 'te-IN' },
  { code: 'hi', label: 'Hindi', nativeLabel: 'हिन्दी', speechLang: 'hi-IN' },
];

export const UI_COPY = {
  en: {
    brandTagline: 'Citizen Service Assistance Desk',
    languageLabel: 'Language',
    themeToggleToDark: 'Switch to dark mode',
    themeToggleToLight: 'Switch to light mode',
    lightLabel: 'Light',
    darkLabel: 'Dark',
    welcomeHeading: 'Welcome to Your Service Centre',
    welcomeSubtitle:
      'Get clear checklists for certificates, documents, fees, and counter procedures before you wait in line.',
    selectInstitutionTitle: 'Select Service Institution',
    selectInstitutionHint: 'Choose where you are visiting today',
    branchLabel: 'Branch / Location (Demo)',
    otherLocationOption: 'Other / Custom Location',
    customBranchPlaceholder: 'Enter your service centre or branch location',
    activeDeskLabel: 'Selected Service Desk',
    howCanIHelp: 'How can I help you today?',
    speakNow: 'Speak Now',
    listeningNow: 'Listening… Tap to Stop',
    voiceSubhint: 'Tap the microphone and ask in Telugu, Hindi, or English',
    voiceListeningHint: 'Speak clearly about the certificate or service you need.',
    voiceUnsupportedNotice:
      'Speech recognition is not supported in this browser. Please type your question below or pick a service.',
    voicePermissionDeniedNotice:
      'Microphone permission was denied. Allow mic access in browser settings or type your question below.',
    voiceNoSpeechNotice:
      'No speech was detected. Please tap "Speak Now" and try again, or type your question below.',
    voiceErrorNotice:
      'Could not capture voice audio cleanly. You can retry or type your question below.',
    orTypeBelow: 'Or type your question instead',
    textInputLabel: 'Ask by typing',
    textInputPlaceholder:
      'e.g., What documents are required for an Income Certificate?',
    askButton: 'Ask Desk',
    clearButton: 'Clear',
    servicesHeading: 'Available Services at',
    servicesSubheading: 'Tap any service to check required documents and procedures',
    docsTag: 'Documents & Steps',
    loadingGuidance: 'Checking verified service requirements...',
    errorTitle: 'Could not reach the guidance desk',
    errorDefault:
      'Unable to connect to the Vaaradhi backend server. Make sure FastAPI is running on port 8000.',
    retryButton: 'Retry',
    demoModeBadge: 'Demo Mode · Verified Civic Data',
    aiModeBadge: 'AI Assisted · Grounded',
    listenButton: 'Listen',
    stopSpeakingButton: 'Stop Audio',
    repeatButton: 'Repeat',
    loadingVoicesButton: 'Checking voices...',
    ttsUnsupported: 'Voice playback is not supported in this browser.',
    ttsMissingLanguageVoice:
      'No {lang} voice was found in this browser or OS. To hear {lang}, install the {lang} speech voice in Windows Settings (Time & language → Speech → Add voices) or open Vaaradhi in Microsoft Edge with online Natural voices enabled.',
    ttsPlaybackError:
      'Speech playback failed in this browser. Please check your device audio or read the checklist below.',
    yourQuestionLabel: 'Your Question',
    followUpTitle: 'Tailor Your Checklist (Follow-up Questions)',
    updateChecklistButton: 'Update Checklist',
    infoNeededTitle: 'Information You Should Keep Ready',
    documentsTitle: 'Required Document Checklist',
    stepsTitle: 'Steps to Apply',
    feesTimelineTitle: 'Fees & Processing Time',
    requiresConfirmationTitle: 'Confirm Locally Before Visiting',
    officialSourceLabel: 'Official Portal',
    lastVerifiedLabel: 'Last Verified',
    whatsappTitle: 'WhatsApp Document Checklist',
    whatsappHint:
      'Review or edit the checklist message below before opening WhatsApp. Nothing is sent automatically.',
    openWhatsAppButton: 'Open in WhatsApp',
    copyMessageButton: 'Copy Checklist',
    copiedLabel: 'Copied!',
    feedbackTitle: 'Share Feedback',
    feedbackSubtitle: 'Help us improve guidance clarity without sharing personal details.',
    feedbackHelpfulLabel: 'Was the information helpful?',
    feedbackAccurateLabel: 'Was the document checklist accurate?',
    feedbackRatingLabel: 'Experience rating',
    feedbackSuggestionsLabel: 'Optional suggestions',
    feedbackSuggestionsPlaceholder: 'Share any suggestions (do not enter phone, Aadhaar, or personal info)',
    feedbackYes: 'Yes',
    feedbackPartially: 'Partially',
    feedbackNo: 'No',
    feedbackUnsure: 'Not sure yet',
    feedbackSubmitButton: 'Submit Feedback',
    feedbackPrivacyNote: 'Anonymous feedback only · Verified rules never auto-change',
    feedbackSuccessTitle: 'Feedback Recorded',
    feedbackSuccessDefault: 'Thank you! Your feedback has been saved.',
    feedbackErrorDefault: 'Could not submit feedback right now. Please try again.',
    disclaimer:
      'VAARADHI is an independent citizen service guidance assistant and is not affiliated with any government agency, MeeSeva, bank, or postal authority.',
    accessibilityNote: 'Voice-first & keyboard accessible',
  },
  te: {
    brandTagline: 'పౌర సేవా సహాయ కేంద్రం',
    languageLabel: 'భాష',
    themeToggleToDark: 'డార్క్ మోడ్‌కు మార్చండి',
    themeToggleToLight: 'లైట్ మోడ్‌కు మార్చండి',
    lightLabel: 'లైట్',
    darkLabel: 'డార్క్',
    welcomeHeading: 'Welcome to Your Service Centre',
    welcomeSubtitle:
      'క్యూలో నిలబడే ముందు సర్టిఫికెట్లు, పత్రాలు, ఫీజులు మరియు కౌంటర్ విధానాలను స్పష్టంగా తెలుసుకోండి.',
    selectInstitutionTitle: 'సేవా సంస్థను ఎంచుకోండి',
    selectInstitutionHint: 'మీరు ఈరోజు సందర్శించే కేంద్రాన్ని ఎంచుకోండి',
    branchLabel: 'శాఖ / ప్రాంతం (డెమో)',
    otherLocationOption: 'ఇతర / కస్టమ్ ప్రాంతం',
    customBranchPlaceholder: 'మీ సేవా కేంద్రం లేదా శాఖ ప్రాంతాన్ని నమోదు చేయండి',
    activeDeskLabel: 'ఎంచుకున్న సేవా కేంద్రం',
    howCanIHelp: 'నేను మీకు ఈరోజు ఎలా సహాయం చేయగలను?',
    speakNow: 'Speak Now',
    listeningNow: 'వింటోంది… ఆపడానికి నొక్కండి',
    voiceSubhint: 'మైక్రోఫోన్ నొక్కి తెలుగు, హిందీ లేదా ఇంగ్లీష్‌లో అడగండి',
    voiceListeningHint: 'మీకు కావాల్సిన సర్టిఫికెట్ లేదా సేవ గురించి స్పష్టంగా చెప్పండి.',
    voiceUnsupportedNotice:
      'ఈ బ్రౌజర్‌లో వాయిస్ గుర్తింపు అందుబాటులో లేదు. దయచేసి కింద టైప్ చేయండి లేదా సేవను ఎంచుకోండి.',
    voicePermissionDeniedNotice:
      'మైక్రోఫోన్ అనుమతి నిరాకరించబడింది. బ్రౌజర్ సెట్టింగ్స్‌లో అనుమతి ఇవ్వండి లేదా కింద టైప్ చేయండి.',
    voiceNoSpeechNotice:
      'మాట వినిపించలేదు. మళ్ళీ "Speak Now" నొక్కి మాట్లాడండి లేదా కింద టైప్ చేయండి.',
    voiceErrorNotice:
      'వాయిస్ ఆడియో స్పష్టంగా అందలేదు. మళ్ళీ ప్రయత్నించండి లేదా కింద టైప్ చేయండి.',
    orTypeBelow: 'లేదా మీ ప్రశ్నను ఇక్కడ టైప్ చేయండి',
    textInputLabel: 'టైప్ చేసి అడగండి',
    textInputPlaceholder: 'ఉదా: ఆదాయ ధృవీకరణ పత్రానికి ఏ పత్రాలు అవసరం?',
    askButton: 'అడగండి',
    clearButton: 'తొలగించు',
    servicesHeading: 'అందుబాటులో ఉన్న సేవలు —',
    servicesSubheading: 'కావాల్సిన పత్రాలు మరియు దశలను చూడటానికి సేవపై నొక్కండి',
    docsTag: 'పత్రాలు & విధానం',
    loadingGuidance: 'నిర్ధారిత సేవా వివరాలు తెస్తున్నాము...',
    errorTitle: 'సహాయ సర్వర్‌తో కనెక్ట్ కాలేదు',
    errorDefault:
      'Vaaradhi బ్యాకెండ్ సర్వర్‌తో కనెక్ట్ కాలేదు. FastAPI పోర్ట్ 8000 పై నడుస్తుందో లేదో చూడండి.',
    retryButton: 'మళ్ళీ ప్రయత్నించండి',
    demoModeBadge: 'డెమో మోడ్ · నిర్ధారిత పౌర సమాచారం',
    aiModeBadge: 'AI సహాయంతో · నిర్ధారిత సమాచారం',
    listenButton: 'వినండి',
    stopSpeakingButton: 'ఆపండి',
    repeatButton: 'మళ్ళీ వినండి',
    loadingVoicesButton: 'వాయిస్ తనిఖీ చేస్తోంది...',
    ttsUnsupported: 'ఈ బ్రౌజర్‌లో వాయిస్ ప్లేబ్యాక్ అందుబాటులో లేదు.',
    ttsMissingLanguageVoice:
      'ఈ బ్రౌజర్ లేదా Windows పరికరంలో తెలుగు వాయిస్ (te-IN) అందుబాటులో లేదు. తప్పు ఉచ్చారణను నివారించడానికి వాయిస్ ఆపబడింది. తెలుగు వాయిస్ వినడానికి Windows Settings (Time & language → Speech → Add voices → Telugu) ఇన్‌స్టాల్ చేయండి లేదా Microsoft Edge వాడండి.',
    ttsPlaybackError:
      'ఈ బ్రౌజర్‌లో వాయిస్ ప్లేబ్యాక్ విఫలమైంది. దయచేసి పరికర ఆడియో తనిఖీ చేయండి లేదా కింది చెక్‌లిస్ట్ చదవండి.',
    yourQuestionLabel: 'మీ ప్రశ్న',
    followUpTitle: 'ఖచ్చితమైన జాబితా కోసం వివరాలు ఎంచుకోండి',
    updateChecklistButton: 'జాబితా అప్‌డేట్ చేయండి',
    infoNeededTitle: 'మీ వద్ద సిద్ధంగా ఉంచుకోవాల్సిన వివరాలు',
    documentsTitle: 'అవసరమైన పత్రాల చెక్‌లిస్ట్',
    stepsTitle: 'దరఖాస్తు విధానం',
    feesTimelineTitle: 'రుసుము & జారీ సమయం',
    requiresConfirmationTitle: 'వెళ్ళే ముందు స్థానికంగా నిర్ధారించుకోండి',
    officialSourceLabel: 'అధికారిక పోర్టల్',
    lastVerifiedLabel: 'చివరిగా నిర్ధారించిన తేదీ',
    whatsappTitle: 'WhatsApp పత్రాల చెక్‌లిస్ట్',
    whatsappHint:
      'WhatsApp తెరిచే ముందు కింది సందేశాన్ని పరిశీలించండి లేదా మార్చండి. ఏదీ స్వయంచాలకంగా పంపబడదు.',
    openWhatsAppButton: 'WhatsApp లో తెరవండి',
    copyMessageButton: 'కాపీ చేయండి',
    copiedLabel: 'కాపీ అయింది!',
    feedbackTitle: 'అభిప్రాయం తెలియజేయండి (Share Feedback)',
    feedbackSubtitle: 'వ్యక్తిగత వివరాలు లేకుండా సమాచార స్పష్టతను మెరుగుపరచడంలో సహాయపడండి.',
    feedbackHelpfulLabel: 'ఈ సమాచారం ఉపయోగకరంగా ఉందా?',
    feedbackAccurateLabel: 'పత్రాల చెక్‌లిస్ట్ ఖచ్చితంగా ఉందా?',
    feedbackRatingLabel: 'మీ అనుభవ రేటింగ్ (1–5)',
    feedbackSuggestionsLabel: 'సూచనలు (ఐచ్ఛికం)',
    feedbackSuggestionsPlaceholder: 'మీ సూచనలు రాయండి (ఫోన్ నంబర్, ఆధార్ వంటి వ్యక్తిగత వివరాలు రాయకండి)',
    feedbackYes: 'అవును',
    feedbackPartially: 'కొంతవరకు',
    feedbackNo: 'లేదు',
    feedbackUnsure: 'ఇంకా తెలియదు',
    feedbackSubmitButton: 'అభిప్రాయం పంపండి',
    feedbackPrivacyNote: 'అనామక అభిప్రాయం మాత్రమే · నిబంధనలు స్వయంచాలకంగా మారవు',
    feedbackSuccessTitle: 'అభిప్రాయం నమోదైంది',
    feedbackSuccessDefault: 'ధన్యవాదాలు! మీ అభిప్రాయం సేవ్ చేయబడింది.',
    feedbackErrorDefault: 'ప్రస్తుతం అభిప్రాయం పంపలేకపోయాము. దయచేసి మళ్ళీ ప్రయత్నించండి.',
    disclaimer:
      'VAARADHI ఒక స్వతంత్ర పౌర సేవా మార్గదర్శక సహాయకం మాత్రమే. ఇది ఏ ప్రభుత్వ సంస్థ, మీసేవ, బ్యాంకు లేదా పోస్టల్ విభాగానికి చెందినది కాదు.',
    accessibilityNote: 'వాయిస్ మరియు కీబోర్డ్ సౌకర్యంతో అందుబాటులో ఉంది',
  },
  hi: {
    brandTagline: 'नागरिक सेवा सहायता डेस्क',
    languageLabel: 'भाषा',
    themeToggleToDark: 'डार्क मोड चालू करें',
    themeToggleToLight: 'लाइट मोड चालू करें',
    lightLabel: 'लाइट',
    darkLabel: 'डार्क',
    welcomeHeading: 'Welcome to Your Service Centre',
    welcomeSubtitle:
      'कतार में लगने से पहले प्रमाण-पत्र, आवश्यक दस्तावेज़, शुल्क और काउंटर प्रक्रिया की स्पष्ट जानकारी प्राप्त करें।',
    selectInstitutionTitle: 'सेवा संस्थान चुनें',
    selectInstitutionHint: 'चुनें कि आप आज किस केंद्र पर जा रहे हैं',
    branchLabel: 'शाखा / स्थान (डेमो)',
    otherLocationOption: 'अन्य / कस्टम स्थान',
    customBranchPlaceholder: 'अपने सेवा केंद्र या शाखा का स्थान लिखें',
    activeDeskLabel: 'चयनित सेवा केंद्र',
    howCanIHelp: 'आज मैं आपकी क्या मदद कर सकता हूँ?',
    speakNow: 'Speak Now',
    listeningNow: 'सुन रहा हूँ… रोकने के लिए दबाएँ',
    voiceSubhint: 'माइक दबाएँ और तेलुगु, हिंदी या अंग्रेज़ी में पूछें',
    voiceListeningHint: 'कृपया अपनी ज़रूरत के प्रमाण-पत्र या सेवा के बारे में बोलें।',
    voiceUnsupportedNotice:
      'इस ब्राउज़र में वॉइस पहचान उपलब्ध नहीं है। कृपया नीचे टाइप करें या कोई सेवा चुनें।',
    voicePermissionDeniedNotice:
      'माइक्रोफ़ोन अनुमति अस्वीकार की गई है। ब्राउज़र सेटिंग में अनुमति दें या नीचे टाइप करें।',
    voiceNoSpeechNotice:
      'कोई आवाज़ सुनाई नहीं दी। कृपया "Speak Now" दबाकर फिर से बोलें या नीचे टाइप करें।',
    voiceErrorNotice:
      'वॉइस ऑडियो साफ़ नहीं मिला। आप पुनः प्रयास कर सकते हैं या नीचे टाइप कर सकते हैं।',
    orTypeBelow: 'या अपना प्रश्न नीचे लिखें',
    textInputLabel: 'लिखकर पूछें',
    textInputPlaceholder:
      'जैसे: आय प्रमाण पत्र बनवाने के लिए कौन-से दस्तावेज़ चाहिए?',
    askButton: 'पूछें',
    clearButton: 'साफ़ करें',
    servicesHeading: 'उपलब्ध सेवाएँ —',
    servicesSubheading: 'दस्तावेज़ और प्रक्रिया जानने के लिए किसी सेवा पर टैप करें',
    docsTag: 'दस्तावेज़ व प्रक्रिया',
    loadingGuidance: 'सत्यापित सेवा जानकारी प्राप्त की जा रही है...',
    errorTitle: 'सहायता सर्वर से संपर्क नहीं हो सका',
    errorDefault:
      'Vaaradhi बैकएंड सर्वर से जुड़ नहीं पा रहे हैं। कृपया सुनिश्चित करें कि FastAPI पोर्ट 8000 पर चल रहा है।',
    retryButton: 'पुनः प्रयास करें',
    demoModeBadge: 'डेमो मोड · सत्यापित नागरिक जानकारी',
    aiModeBadge: 'AI सहायता · सत्यापित आधार',
    listenButton: 'सुनें',
    stopSpeakingButton: 'ऑडियो रोकें',
    repeatButton: 'दोबारा सुनें',
    loadingVoicesButton: 'वॉइस जाँच रहा है...',
    ttsUnsupported: 'इस ब्राउज़र में वॉइस प्लेबैक उपलब्ध नहीं है।',
    ttsMissingLanguageVoice:
      'इस ब्राउज़र या Windows डिवाइस पर हिंदी वॉइस (hi-IN) उपलब्ध नहीं है। गलत उच्चारण से बचने के लिए ऑडियो रोका गया है। हिंदी वॉइस सुनने के लिए Windows Settings (Time & language → Speech → Add voices → Hindi) इंस्टॉल करें या Microsoft Edge उपयोग करें।',
    ttsPlaybackError:
      'इस ब्राउज़र में वॉइस प्लेबैक विफल रहा। कृपया डिवाइस ऑडियो जाँचें या नीचे दी गई सूची पढ़ें।',
    yourQuestionLabel: 'आपका प्रश्न',
    followUpTitle: 'अपनी सूची सटीक बनाने के लिए प्रश्न चुनें',
    updateChecklistButton: 'सूची अपडेट करें',
    infoNeededTitle: 'तैयार रखने योग्य जानकारी',
    documentsTitle: 'आवश्यक दस्तावेज़ सूची',
    stepsTitle: 'आवेदन करने के चरण',
    feesTimelineTitle: 'शुल्क व प्रक्रिया समय',
    requiresConfirmationTitle: 'जाने से पहले स्थानीय पुष्टि करें',
    officialSourceLabel: 'अधिकृत पोर्टल',
    lastVerifiedLabel: 'अंतिम सत्यापन',
    whatsappTitle: 'WhatsApp दस्तावेज़ सूची',
    whatsappHint:
      'WhatsApp खोलने से पहले नीचे दिए संदेश को देखें या संपादित करें। कुछ भी स्वतः नहीं भेजा जाता।',
    openWhatsAppButton: 'WhatsApp में खोलें',
    copyMessageButton: 'सूची कॉपी करें',
    copiedLabel: 'कॉपी हो गया!',
    feedbackTitle: 'प्रतिक्रिया साझा करें (Share Feedback)',
    feedbackSubtitle: 'बिना किसी व्यक्तिगत जानकारी के मार्गदर्शन की गुणवत्ता सुधारने में मदद करें।',
    feedbackHelpfulLabel: 'क्या यह जानकारी उपयोगी थी?',
    feedbackAccurateLabel: 'क्या दस्तावेज़ सूची सटीक थी?',
    feedbackRatingLabel: 'अनुभव रेटिंग (1–5)',
    feedbackSuggestionsLabel: 'सुझाव (वैकल्पिक)',
    feedbackSuggestionsPlaceholder: 'अपने सुझाव लिखें (फ़ोन, आधार या व्यक्तिगत जानकारी न लिखें)',
    feedbackYes: 'हाँ',
    feedbackPartially: 'आंशिक रूप से',
    feedbackNo: 'नहीं',
    feedbackUnsure: 'अभी निश्चित नहीं',
    feedbackSubmitButton: 'प्रतिक्रिया भेजें',
    feedbackPrivacyNote: 'केवल अनाम प्रतिक्रिया · सत्यापित नियम स्वतः नहीं बदलते',
    feedbackSuccessTitle: 'प्रतिक्रिया दर्ज हुई',
    feedbackSuccessDefault: 'धन्यवाद! आपकी प्रतिक्रिया सहेजी गई है।',
    feedbackErrorDefault: 'अभी प्रतिक्रिया सबमिट नहीं हो सकी। कृपया पुनः प्रयास करें।',
    disclaimer:
      'VAARADHI एक स्वतंत्र नागरिक सेवा मार्गदर्शन सहायक है और किसी भी सरकारी विभाग, मीसेवा, बैंक या डाक प्राधिकरण से संबद्ध नहीं है।',
    accessibilityNote: 'वॉइस और कीबोर्ड उपयोग के लिए सुलभ',
  },
};

export const INSTITUTIONS = [
  {
    id: 'meeseva',
    icon: 'building',
    accent: '#133A6A',
    name: {
      en: 'MeeSeva Centre',
      te: 'మీసేవ కేంద్రం',
      hi: 'मीसेवा केंद्र',
    },
    shortDesc: {
      en: 'AP MeeSeva certificates, revenue records & applications',
      te: 'AP మీసేవ ధృవీకరణ పత్రాలు, రెవెన్యూ రికార్డులు & దరఖాస్తులు',
      hi: 'AP मीसेवा प्रमाण-पत्र, राजस्व अभिलेख और आवेदन',
    },
    branches: [
      {
        id: 'ms-vijayawada',
        label: {
          en: 'Demo: Vijayawada Central MeeSeva Desk',
          te: 'డెమో: విజయవాడ సెంట్రల్ మీసేవ కేంద్రం',
          hi: 'डेमो: विजयवाड़ा सेंट्रल मीसेवा केंद्र',
        },
      },
      {
        id: 'ms-visakhapatnam',
        label: {
          en: 'Demo: Visakhapatnam Zone MeeSeva Counter',
          te: 'డెమో: విశాఖపట్నం జోన్ మీసేవ కౌంటర్',
          hi: 'डेमो: विशाखापत्तनम ज़ोन मीसेवा काउंटर',
        },
      },
      {
        id: 'ms-tirupati',
        label: {
          en: 'Demo: Tirupati Town MeeSeva Centre',
          te: 'డెమో: తిరుపతి పట్టణ మీసేవ కేంద్రం',
          hi: 'डेमो: तिरुपति नगर मीसेवा केंद्र',
        },
      },
      {
        id: 'ms-guntur',
        label: {
          en: 'Demo: Guntur Ward Sachivalayam Desk',
          te: 'డెమో: గుంటూరు వార్డు సచివాలయ కేంద్రం',
          hi: 'डेमो: गुंटूर वार्ड सचिवालय डेस्क',
        },
      },
      {
        id: 'ms-kakinada',
        label: {
          en: 'Demo: Kakinada Mandal MeeSeva Counter',
          te: 'డెమో: కాకినాడ మండల మీసేవ కౌంటర్',
          hi: 'डेमो: काकीनाडा मंडल मीसेवा काउंटर',
        },
      },
    ],
    services: [
      {
        id: 'birth-cert',
        title: {
          en: 'Birth Certificate',
          te: 'జనన ధృవీకరణ పత్రం',
          hi: 'जन्म प्रमाण पत्र',
        },
        summary: {
          en: 'Already registered copy, Late Registration (>1 year), or corrections',
          te: 'నమోదైన కాపీ, ఆలస్య నమోదు (>1 ఏడాది), లేదా సవరణలు',
          hi: 'पहले से पंजीकृत प्रति, विलंबित पंजीकरण (>1 वर्ष), या सुधार',
        },
        sampleQuestion: {
          en: 'What documents and steps are needed for an AP MeeSeva Birth Certificate?',
          te: 'AP మీసేవలో జనన ధృవీకరణ పత్రానికి ఏ పత్రాలు మరియు దశలు అవసరం?',
          hi: 'AP मीसेवा में जन्म प्रमाण पत्र के लिए कौन-से दस्तावेज़ और चरण आवश्यक हैं?',
        },
      },
      {
        id: 'income-cert',
        title: {
          en: 'Income Certificate',
          te: 'ఆదాయ ధృవీకరణ పత్రం',
          hi: 'आय प्रमाण पत्र',
        },
        summary: {
          en: 'Aadhaar, address proof, Rice Card (if available) & income proof',
          te: 'ఆధార్, చిరునామా ఆధారం, రైస్ కార్డు & ఆదాయ వివరాలు',
          hi: 'आधार, पता प्रमाण, राइस कार्ड (यदि हो) व आय प्रमाण',
        },
        sampleQuestion: {
          en: 'What documents are required for an Income Certificate at AP MeeSeva?',
          te: 'AP మీసేవలో ఆదాయ ధృవీకరణ పత్రానికి ఏ పత్రాలు అవసరం?',
          hi: 'AP मीसेवा से आय प्रमाण पत्र बनवाने के लिए कौन-से दस्तावेज़ चाहिए?',
        },
      },
      {
        id: 'caste-cert',
        title: {
          en: 'Caste / Integrated Certificate',
          te: 'కుల / ఇంటిగ్రేటెడ్ ధృవీకరణ పత్రం',
          hi: 'जाति / एकीकृत प्रमाण पत्र',
        },
        summary: {
          en: 'Community, Nativity & DOB proof, school records & family caste copy',
          te: 'కులం, స్థానికత & పుట్టిన తేదీ ఆధారం, స్టడీ సర్టిఫికెట్లు',
          hi: 'समुदाय, मूल निवास व जन्म तिथि प्रमाण, स्कूल रिकॉर्ड व पारिवारिक जाति प्रति',
        },
        sampleQuestion: {
          en: 'How do I apply for a Caste (Integrated) Certificate at AP MeeSeva?',
          te: 'AP మీసేవలో కుల (ఇంటిగ్రేటెడ్) ధృవీకరణ పత్రానికి ఎలా దరఖాస్తు చేయాలి?',
          hi: 'AP मीसेवा से जाति (एकीकृत) प्रमाण पत्र के लिए आवेदन कैसे करें?',
        },
      },
      {
        id: 'residence-cert',
        title: {
          en: 'Residence Certificate',
          te: 'నివాస ధృవీకరణ పత్రం',
          hi: 'निवास प्रमाण पत्र',
        },
        summary: {
          en: 'General or Passport format with ID proof, utility/house tax bill & photo',
          te: 'సాధారణ లేదా పాస్‌పోర్ట్ రకం: గుర్తింపు కార్డు, ఇంటి పన్ను/కరెంట్ బిల్లు',
          hi: 'सामान्य या पासपोर्ट प्रारूप: पहचान पत्र, बिजली/मकान कर बिल व फ़ोटो',
        },
        sampleQuestion: {
          en: 'What documents do I need for a Residence Certificate via AP MeeSeva?',
          te: 'AP మీసేవ ద్వారా నివాస ధృవీకరణ పత్రానికి ఏ పత్రాలు కావాలి?',
          hi: 'AP मीसेवा के माध्यम से निवास प्रमाण पत्र के लिए क्या दस्तावेज़ चाहिए?',
        },
      },
    ],
  },
  {
    id: 'banks',
    icon: 'landmark',
    accent: '#1B5E20',
    name: {
      en: 'Banks',
      te: 'బ్యాంకులు',
      hi: 'बैंक',
    },
    shortDesc: {
      en: 'Account KYC, passbook, cards, DBT seeding & transfers',
      te: 'ఖాతా KYC, పాస్‌బుక్, కార్డులు, DBT సీడింగ్ & బదిలీలు',
      hi: 'खाता केवाईसी, पासबुक, कार्ड, DBT सीडिंग व ट्रांसफर',
    },
    branches: [
      {
        id: 'bank-city-main',
        label: {
          en: 'Demo: City Main Bank Branch',
          te: 'డెమో: నగర ప్రధాన బ్యాంకు శాఖ',
          hi: 'डेमो: शहर मुख्य बैंक शाखा',
        },
      },
      {
        id: 'bank-district-central',
        label: {
          en: 'Demo: District Central Bank Branch',
          te: 'డెమో: జిల్లా కేంద్ర బ్యాంకు శాఖ',
          hi: 'डेमो: जिला केंद्रीय बैंक शाखा',
        },
      },
      {
        id: 'bank-local-town',
        label: {
          en: 'Demo: Local Town Bank Branch',
          te: 'డెమో: స్థానిక పట్టణ బ్యాంకు శాఖ',
          hi: 'डेमो: स्थानीय नगर बैंक शाखा',
        },
      },
      {
        id: 'bank-rural',
        label: {
          en: 'Demo: Regional Rural Bank Branch',
          te: 'డెమో: ప్రాంతీయ గ్రామీణ బ్యాంకు శాఖ',
          hi: 'डेमो: क्षेत्रीय ग्रामीण बैंक शाखा',
        },
      },
      {
        id: 'bank-mandal',
        label: {
          en: 'Demo: Mandal / Block Bank Counter',
          te: 'డెమో: మండల బ్యాంకు కౌంటర్',
          hi: 'डेमो: मंडल / ब्लॉक बैंक काउंटर',
        },
      },
    ],
    services: [
      {
        id: 'bank-kyc',
        title: {
          en: 'Account KYC / Re-KYC Update',
          te: 'ఖాతా KYC / Re-KYC నవీకరణ',
          hi: 'खाता KYC / Re-KYC अपडेट',
        },
        summary: {
          en: 'Aadhaar, PAN Card, recent photo & filled KYC self-declaration form',
          te: 'ఆధార్, పాన్ కార్డు, ఫోటో & KYC ఫారం',
          hi: 'आधार, पैन कार्ड, पासपोर्ट फ़ोटो और KYC फॉर्म',
        },
        sampleQuestion: {
          en: 'What documents are required to complete or update Re-KYC at a bank branch?',
          te: 'బ్యాంకు శాఖలో Re-KYC పూర్తి చేయడానికి ఏ పత్రాలు కావాలి?',
          hi: 'बैंक शाखा में Re-KYC अपडेट कराने के लिए कौन-से दस्तावेज़ चाहिए?',
        },
      },
      {
        id: 'bank-dbt',
        title: {
          en: 'Aadhaar Seeding & DBT Linking',
          te: 'ఆధార్ సీడింగ్ & DBT లింకింగ్',
          hi: 'आधार सीडिंग व DBT लिंकिंग',
        },
        summary: {
          en: 'NPCI mapper consent form, Aadhaar copy & active bank passbook',
          te: 'NPCI సమ్మతి ఫారం, ఆధార్ కాపీ & బ్యాంక్ పాస్‌బుక్',
          hi: 'NPCI सहमति फॉर्म, आधार प्रति व सक्रिय पासबुक',
        },
        sampleQuestion: {
          en: 'How do I link Aadhaar for government DBT benefits in my bank account?',
          te: 'నా బ్యాంకు ఖాతాకు DBT ప్రయోజనాల కోసం ఆధార్ సీడింగ్ ఎలా చేయించాలి?',
          hi: 'सरकारी DBT लाभ के लिए बैंक खाते में आधार सीडिंग कैसे कराएँ?',
        },
      },
      {
        id: 'bank-card-passbook',
        title: {
          en: 'ATM Card, Passbook & Account Transfer',
          te: 'ఏటీఎం కార్డ్, పాస్‌బుక్ & ఖాతా బదిలీ',
          hi: 'एटीएम कार्ड, पासबुक व खाता ट्रांसफर',
        },
        summary: {
          en: 'Passbook, original ID proof, target branch IFSC & request form',
          te: 'పాస్‌బుక్, ఒరిజినల్ గుర్తింపు కార్డు, IFSC & దరఖాస్తు ఫారం',
          hi: 'पासबुक, मूल पहचान पत्र, नई शाखा का IFSC व आवेदन फॉर्म',
        },
        sampleQuestion: {
          en: 'What documents should I bring to request a debit card or transfer my bank branch?',
          te: 'డెబిట్ కార్డు లేదా బ్యాంకు ఖాతా బదిలీ కోసం ఏ పత్రాలు తీసుకురావాలి?',
          hi: 'नया डेबिट कार्ड लेने या बैंक खाता ट्रांसफर कराने के लिए क्या दस्तावेज़ चाहिए?',
        },
      },
      {
        id: 'bank-nominee-pension',
        title: {
          en: 'Nominee Update & Life Certificate',
          te: 'నామినీ మార్పు & జీవన్ ప్రమాణ్',
          hi: 'नॉमिनी अपडेट व जीवन प्रमाण',
        },
        summary: {
          en: 'Form DA-1, Aadhaar, PPO copy (for pensioners) & passbook',
          te: 'ఫారం DA-1, ఆధార్, PPO కాపీ & బ్యాంకు పాస్‌బుక్',
          hi: 'फ़ॉर्म DA-1, आधार, PPO प्रति (पेंशनर्स हेतु) व पासबुक',
        },
        sampleQuestion: {
          en: 'How do I update a bank account nominee or submit an annual Life Certificate?',
          te: 'బ్యాంకు ఖాతాలో నామినీ మార్పు లేదా జీవన్ ప్రమాణ్ ఎలా సమర్పించాలి?',
          hi: 'बैंक खाते में नॉमिनी अपडेट करने या जीवन प्रमाण जमा करने की प्रक्रिया क्या है?',
        },
      },
    ],
  },
  {
    id: 'post-office',
    icon: 'mail',
    accent: '#B45309',
    name: {
      en: 'Post Office',
      te: 'పోస్ట్ ఆఫీస్',
      hi: 'डाकघर',
    },
    shortDesc: {
      en: 'Speed Post, savings schemes, IPPB & Aadhaar desks',
      te: 'స్పీడ్ పోస్ట్, పొదుపు పథకాలు, IPPB & ఆధార్ సేవలు',
      hi: 'स्पीड पोस्ट, बचत योजनाएँ, IPPB व आधार सेवाएँ',
    },
    branches: [
      {
        id: 'po-head',
        label: {
          en: 'Demo: City Head Post Office',
          te: 'డెమో: నగర ప్రధాన తపాలా కార్యాలయం',
          hi: 'डेमो: शहर प्रधान डाकघर',
        },
      },
      {
        id: 'po-sub-town',
        label: {
          en: 'Demo: Sub Post Office — Town Centre',
          te: 'డెమో: సబ్ పోస్ట్ ఆఫీస్ — పట్టణ కేంద్రం',
          hi: 'डेमो: उप डाकघर — नगर केंद्र',
        },
      },
      {
        id: 'po-gpo',
        label: {
          en: 'Demo: District GPO Counter',
          te: 'డెమో: జిల్లా GPO కౌంటర్',
          hi: 'डेमो: जिला GPO काउंटर',
        },
      },
      {
        id: 'po-branch-rural',
        label: {
          en: 'Demo: Village Branch Post Office',
          te: 'డెమో: గ్రామ శాఖ పోస్ట్ ఆఫీస్',
          hi: 'डेमो: ग्रामीण शाखा डाकघर',
        },
      },
      {
        id: 'po-aadhaar-desk',
        label: {
          en: 'Demo: Local Post Office Aadhaar Desk',
          te: 'డెమో: స్థానిక పోస్ట్ ఆఫీస్ ఆధార్ కౌంటర్',
          hi: 'डेमो: स्थानीय डाकघर आधार काउंटर',
        },
      },
    ],
    services: [
      {
        id: 'post-ssy',
        title: {
          en: 'Sukanya Samriddhi / PPF / MIS Account',
          te: 'సుకన్య సమృద్ధి / PPF / MIS ఖాతా',
          hi: 'सुकन्या समृद्धि / PPF / MIS खाता',
        },
        summary: {
          en: 'Child birth certificate (for SSY), parent Aadhaar, PAN & 2 photos',
          te: 'పుట్టిన తేదీ సర్టిఫికెట్, తల్లిదండ్రుల ఆధార్, పాన్ & 2 ఫోటోలు',
          hi: 'जन्म प्रमाण पत्र (SSY हेतु), अभिभावक आधार, पैन व 2 फ़ोटो',
        },
        sampleQuestion: {
          en: 'What documents are needed to open a Sukanya Samriddhi Yojana account at the Post Office?',
          te: 'పోస్ట్ ఆఫీసులో సుకన్య సమృద్ధి ఖాతా తెరవడానికి ఏ పత్రాలు కావాలి?',
          hi: 'डाकघर में सुकन्या समृद्धि खाता खोलने के लिए कौन-से दस्तावेज़ चाहिए?',
        },
      },
      {
        id: 'post-aadhaar',
        title: {
          en: 'Aadhaar Mobile / Address Update Counter',
          te: 'ఆధార్ మొబైల్ / చిరునామా మార్పు కౌంటర్',
          hi: 'आधार मोबाइल / पता अपडेट काउंटर',
        },
        summary: {
          en: 'Original Aadhaar, valid address PoA document & biometric check',
          te: 'ఒరిజినల్ ఆధార్, చిరునామా ఆధార పత్రం & బయోమెట్రిక్',
          hi: 'मूल आधार, मान्य पता प्रमाण पत्र और बायोमेट्रिक सत्यापन',
        },
        sampleQuestion: {
          en: 'Can I update my mobile number in Aadhaar at the Post Office and what should I bring?',
          te: 'పోస్ట్ ఆఫీసులో ఆధార్ మొబైల్ నంబర్ మార్పుకు ఏమి తీసుకురావాలి?',
          hi: 'डाकघर में आधार से मोबाइल नंबर जोड़ने या बदलने के लिए क्या साथ लाएँ?',
        },
      },
      {
        id: 'post-speed',
        title: {
          en: 'Speed Post, Registered Post & Parcel',
          te: 'స్పీడ్ పోస్ట్, రిజిస్టర్డ్ పోస్ట్ & పార్శిల్',
          hi: 'स्पीड पोस्ट, रजिस्टर्ड पोस्ट व पार्सल',
        },
        summary: {
          en: 'Sender/receiver PIN codes, mobile number & sealed item verification',
          te: 'పిన్ కోడ్‌లు, ఫోన్ నంబర్ & ప్యాకింగ్ మార్గదర్శకాలు',
          hi: 'प्रेषक व प्राप्तकर्ता का पिन कोड, मोबाइल नंबर व पैकिंग नियम',
        },
        sampleQuestion: {
          en: 'What are the rules and tracking steps for sending important documents via Speed Post?',
          te: 'స్పీడ్ పోస్ట్ ద్వారా ముఖ్య పత్రాలు పంపే విధానం మరియు ట్రాకింగ్ ఎలా?',
          hi: 'स्पीड पोस्ट से ज़रूरी दस्तावेज़ भेजने और ट्रैक करने की प्रक्रिया क्या है?',
        },
      },
      {
        id: 'post-ippb',
        title: {
          en: 'India Post Payments Bank (IPPB) & Child Aadhaar',
          te: 'IPPB ఖాతా & పిల్లల ఆధార్ (CELC)',
          hi: 'इंडिया पोस्ट पेमेंट्स बैंक (IPPB) व बाल आधार',
        },
        summary: {
          en: 'Aadhaar, mobile number, birth certificate for child enrolment',
          te: 'ఆధార్, మొబైల్ నంబర్, పిల్లల జనన ధృవీకరణ పత్రం',
          hi: 'आधार, मोबाइल नंबर व बच्चों के नामांकन हेतु जन्म प्रमाण पत्र',
        },
        sampleQuestion: {
          en: 'How does Child Aadhaar enrolment (under 5 years) work at the Post Office?',
          te: '5 ఏళ్లలోపు పిల్లలకు పోస్ట్ ఆఫీసులో ఆధార్ ఎలా చేయిస్తారు?',
          hi: 'डाकघर में 5 वर्ष से कम उम्र के बच्चे का आधार नामांकन कैसे होता है?',
        },
      },
    ],
  },
  {
    id: 'other-civic',
    icon: 'compass',
    accent: '#0F4C5C',
    name: {
      en: 'Other Civic Services',
      te: 'ఇతర పౌర సేవలు',
      hi: 'अन्य नागरिक सेवाएँ',
    },
    shortDesc: {
      en: 'Ration card, Voter ID, municipal & utility counters',
      te: 'రేషన్ కార్డు, ఓటర్ ఐడీ, మునిసిపల్ & ఇతర సేవలు',
      hi: 'राशन कार्ड, वोटर आईडी, नगर निगम व उपयोगिता सेवाएँ',
    },
    branches: [
      {
        id: 'civic-municipal',
        label: {
          en: 'Demo: Municipal Citizen Service Desk',
          te: 'డెమో: మునిసిపల్ పౌర సేవా కేంద్రం',
          hi: 'डेमो: नगर निगम नागरिक सेवा डेस्क',
        },
      },
      {
        id: 'civic-mandal',
        label: {
          en: 'Demo: Mandal / Taluk Office Desk',
          te: 'డెమో: మండల / తాలూకా కార్యాలయ కౌంటర్',
          hi: 'डेमो: मंडल / तहसील कार्यालय डेस्क',
        },
      },
      {
        id: 'civic-district',
        label: {
          en: 'Demo: District Facilitation Centre',
          te: 'డెమో: జిల్లా పౌర సహాయ కేంద్రం',
          hi: 'डेमो: जिला सुविधा केंद्र',
        },
      },
      {
        id: 'civic-panchayat',
        label: {
          en: 'Demo: Gram Panchayat Citizen Counter',
          te: 'డెమో: గ్రామ పంచాయతీ పౌర కౌంటర్',
          hi: 'डेमो: ग्राम पंचायत नागरिक काउंटर',
        },
      },
      {
        id: 'civic-utility',
        label: {
          en: 'Demo: Civic Utility Billing & Tax Desk',
          te: 'డెమో: పౌర యుటిలిటీ & పన్నుల కౌంటర్',
          hi: 'डेमो: नागरिक उपयोगिता एवं कर डेस्क',
        },
      },
    ],
    services: [
      {
        id: 'civic-ration',
        title: {
          en: 'Ration Card Member Addition / Correction',
          te: 'రేషన్ కార్డులో పేరు చేర్పు / మార్పు',
          hi: 'राशन कार्ड में नाम जोड़ना / सुधार',
        },
        summary: {
          en: 'Existing ration card, Aadhaar of member, marriage/birth proof',
          te: 'ప్రస్తుత రేషన్ కార్డు, ఆధార్, వివాహ/జనన ధృవీకరణ పత్రం',
          hi: 'मौजूदा राशन कार्ड, सदस्य का आधार, विवाह/जन्म प्रमाण पत्र',
        },
        sampleQuestion: {
          en: 'What documents are needed to add a new family member to a Ration Card?',
          te: 'రేషన్ కార్డులో కొత్త కుటుంబ సభ్యుడిని చేర్చడానికి ఏ పత్రాలు కావాలి?',
          hi: 'राशन कार्ड में नए परिवार सदस्य का नाम जुड़वाने के लिए कौन-से दस्तावेज़ चाहिए?',
        },
      },
      {
        id: 'civic-voter',
        title: {
          en: 'Voter ID (EPIC) Registration & Shift',
          te: 'ఓటర్ ఐడీ (EPIC) కొత్త నమోదు & మార్పు',
          hi: 'मतदाता पहचान पत्र (EPIC) पंजीकरण व बदलाव',
        },
        summary: {
          en: 'Form 6 / Form 8, age proof, passport photo & local residence proof',
          te: 'ఫారం 6 / ఫారం 8, వయస్సు ఆధారం, ఫోటో & నివాస ధృవీకరణ',
          hi: 'फ़ॉर्म 6 / फ़ॉर्म 8, आयु प्रमाण, फ़ोटो व वर्तमान पता प्रमाण',
        },
        sampleQuestion: {
          en: 'How do I transfer my Voter ID address to a new constituency using Form 8?',
          te: 'ఫారం 8 ద్వారా ఓటర్ ఐడీ చిరునామాను ఎలా మార్చుకోవాలి?',
          hi: 'फ़ॉर्म 8 के ज़रिए वोटर आईडी में अपना पता कैसे बदलें?',
        },
      },
      {
        id: 'civic-municipal',
        title: {
          en: 'Municipal Property Tax & Water Connection',
          te: 'మునిసిపల్ ఆస్తి పన్ను & నల్లా కనెక్షన్',
          hi: 'नगर निगम संपत्ति कर व जल कनेक्शन',
        },
        summary: {
          en: 'PTIN / assessment number, sale deed copy, Aadhaar & site sketch',
          te: 'PTIN నంబర్, సేల్ డీడ్ కాపీ, ఆధార్ & ఇంటి ప్లాన్',
          hi: 'PTIN नंबर, सेल डीड प्रति, आधार व स्थान विवरण',
        },
        sampleQuestion: {
          en: 'What papers are needed to apply for a new municipal water tap connection?',
          te: 'కొత్త మునిసిపల్ నల్లా కనెక్షన్ కోసం ఏ కాగితాలు అవసరం?',
          hi: 'नए नगर निगम पानी कनेक्शन के आवेदन के लिए क्या दस्तावेज़ लगेंगे?',
        },
      },
      {
        id: 'civic-passport',
        title: {
          en: 'Passport Document Verification',
          te: 'పాస్‌పోర్ట్ పత్రాల పరిశీలన',
          hi: 'पासपोर्ट दस्तावेज़ सत्यापन',
        },
        summary: {
          en: 'Appointment slip, original Aadhaar/PAN, 10th marksheet (ECNR)',
          te: 'అపాయింట్‌మెంట్ స్లిప్, ఒరిజినల్ ఆధార్/పాన్, 10వ తరగతి మెమో',
          hi: 'अपॉइंटमेंट स्लिप, मूल आधार/पैन और 10वीं अंकसूची (ECNR)',
        },
        sampleQuestion: {
          en: 'What original documents should I carry to a Passport verification appointment?',
          te: 'పాస్‌పోర్ట్ పరిశీలన అపాయింట్‌మెంట్‌కు ఏ ఒరిజినల్ పత్రాలు తీసుకెళ్లాలి?',
          hi: 'पासपोर्ट सत्यापन अपॉइंटमेंट के लिए कौन-से मूल दस्तावेज़ साथ ले जाएँ?',
        },
      },
    ],
  },
];
