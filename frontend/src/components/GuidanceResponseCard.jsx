import { useEffect, useRef, useState } from 'react';
import {
  AlertCircle,
  Check,
  CheckCircle2,
  Copy,
  ExternalLink,
  FileCheck2,
  HelpCircle,
  Loader2,
  MessageSquareShare,
  RefreshCw,
  RotateCcw,
  ShieldAlert,
  Square,
  Volume2,
} from 'lucide-react';
import { LANGUAGES } from '../data/civicData';
import { FeedbackSection } from './FeedbackSection';

function normalizeLocale(tag) {
  return (tag || '').replace(/_/g, '-').trim().toLowerCase();
}

function findBestSpeechVoice(voices, speechLang) {
  if (!Array.isArray(voices) || voices.length === 0) {
    return null;
  }

  const target = normalizeLocale(speechLang);
  const baseLang = target.split('-')[0];
  const langNameHints = {
    te: ['telugu', 'తెలుగు'],
    hi: ['hindi', 'हिन्दी', 'हिंदी'],
    en: ['english'],
  };
  const hints = langNameHints[baseLang] || [];

  // 1. Exact locale match (e.g. te-in, hi-in, en-in)
  const exactMatches = voices.filter((v) => normalizeLocale(v.lang) === target);
  if (exactMatches.length > 0) {
    return exactMatches.find((v) => v.localService) || exactMatches[0];
  }

  // 2. Language prefix match (e.g. te, te-*, hi, hi-*)
  const prefixMatches = voices.filter((v) => {
    const loc = normalizeLocale(v.lang);
    return loc === baseLang || loc.startsWith(`${baseLang}-`);
  });
  if (prefixMatches.length > 0) {
    return prefixMatches.find((v) => v.localService) || prefixMatches[0];
  }

  // 3. Name hint fallback ONLY if voice language is unset or matches the same base language
  if (hints.length > 0) {
    const nameMatch = voices.find((v) => {
      const loc = normalizeLocale(v.lang);
      const name = (v.name || '').toLowerCase();
      return (
        hints.some((hint) => name.includes(hint)) &&
        (!loc || loc.startsWith(baseLang))
      );
    });
    if (nameMatch) return nameMatch;
  }

  // Strictly avoid returning an unrelated (e.g. English) voice for Telugu or Hindi
  return null;
}

function waitForSpeechVoices(synth, speechLang, requireStrictVoice, timeoutMs = 1000) {
  const initialVoices = synth.getVoices();
  const hasInitialMatch =
    initialVoices.length > 0 &&
    (!requireStrictVoice || Boolean(findBestSpeechVoice(initialVoices, speechLang)));

  if (hasInitialMatch) {
    return Promise.resolve(initialVoices);
  }

  return new Promise((resolve) => {
    let settled = false;
    let pollTimer = null;
    let timeoutTimer = null;

    const finish = () => {
      if (settled) return;
      settled = true;
      if (pollTimer) window.clearInterval(pollTimer);
      if (timeoutTimer) window.clearTimeout(timeoutTimer);
      if (typeof synth.removeEventListener === 'function') {
        synth.removeEventListener('voiceschanged', handleVoicesChanged);
      }
      resolve(synth.getVoices());
    };

    const handleVoicesChanged = () => {
      const latest = synth.getVoices();
      if (latest.length === 0) return;
      if (!requireStrictVoice || findBestSpeechVoice(latest, speechLang)) {
        finish();
      }
    };

    if (typeof synth.addEventListener === 'function') {
      synth.addEventListener('voiceschanged', handleVoicesChanged);
    }

    pollTimer = window.setInterval(handleVoicesChanged, 150);
    timeoutTimer = window.setTimeout(finish, timeoutMs);
  });
}

function prepareSpokenText(guidance, copy, language) {
  const cleanForSpeech = (text) => {
    let cleaned = (text || '')
      .replace(/\s*->\s*/g, ', ')
      .replace(/\s*\/\s*/g, ', ')
      .replace(/\s+/g, ' ')
      .trim();
    if (language !== 'en') {
      // Remove parenthetical Latin/English abbreviations so Telugu/Hindi voices read smoothly
      cleaned = cleaned.replace(/\([A-Za-z0-9\s,&./-]+\)/g, '').replace(/\s+/g, ' ').trim();
    }
    return cleaned;
  };

  const summary = cleanForSpeech(guidance.speech_summary);
  const docNames = (guidance.document_checklist || [])
    .slice(0, 5)
    .map((d) => cleanForSpeech(d.name))
    .filter(Boolean)
    .join('. ');

  if (!docNames) {
    return summary;
  }
  return `${summary} ${cleanForSpeech(copy.documentsTitle)}: ${docNames}.`;
}

export function GuidanceResponseCard({
  guidance,
  submittedQuery,
  loading,
  error,
  onRetry,
  onApplyFollowUps,
  language,
  copy,
}) {
  const [draftAnswers, setDraftAnswers] = useState(() => {
    if (!guidance) return {};
    const initial = {};
    for (const q of guidance.follow_up_questions || []) {
      if (q.selected_value) {
        initial[q.id] = q.selected_value;
      }
    }
    return initial;
  });
  const [availableVoices, setAvailableVoices] = useState(() => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      return window.speechSynthesis.getVoices();
    }
    return [];
  });
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [isCheckingVoices, setIsCheckingVoices] = useState(false);
  const [ttsNotice, setTtsNotice] = useState('');
  const [whatsappDraft, setWhatsappDraft] = useState(
    () => guidance?.whatsapp_message || ''
  );
  const [copied, setCopied] = useState(false);
  const speakRequestIdRef = useRef(0);
  const delayedSpeakTimerRef = useRef(null);

  const selectedLanguageMeta =
    LANGUAGES.find((item) => item.code === language) || LANGUAGES[0];

  useEffect(() => {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) {
      return undefined;
    }

    const syncVoices = () => {
      setAvailableVoices(window.speechSynthesis.getVoices());
    };

    syncVoices();
    if (typeof window.speechSynthesis.addEventListener === 'function') {
      window.speechSynthesis.addEventListener('voiceschanged', syncVoices);
      return () => {
        window.speechSynthesis.removeEventListener('voiceschanged', syncVoices);
      };
    }

    window.speechSynthesis.onvoiceschanged = syncVoices;
    return () => {
      window.speechSynthesis.onvoiceschanged = null;
    };
  }, []);

  useEffect(() => {
    return () => {
      speakRequestIdRef.current += 1;
      if (delayedSpeakTimerRef.current) {
        window.clearTimeout(delayedSpeakTimerRef.current);
        delayedSpeakTimerRef.current = null;
      }
      if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
    };
  }, [guidance, language]);

  const speakGuidance = async () => {
    if (!guidance) return;
    if (
      typeof window === 'undefined' ||
      !('speechSynthesis' in window) ||
      typeof window.SpeechSynthesisUtterance === 'undefined'
    ) {
      setTtsNotice(copy.ttsUnsupported);
      return;
    }

    const synth = window.speechSynthesis;
    const requestId = speakRequestIdRef.current + 1;
    speakRequestIdRef.current = requestId;

    if (delayedSpeakTimerRef.current) {
      window.clearTimeout(delayedSpeakTimerRef.current);
      delayedSpeakTimerRef.current = null;
    }

    const wasActive = synth.speaking || synth.pending;
    if (wasActive) {
      synth.cancel();
    }

    setTtsNotice('');

    try {
      const requireStrictVoice = language !== 'en';
      let voicePool = synth.getVoices();
      if (voicePool.length === 0) {
        voicePool = availableVoices;
      }

      const needsAsyncVoiceWait =
        voicePool.length === 0 ||
        (requireStrictVoice &&
          !findBestSpeechVoice(voicePool, selectedLanguageMeta.speechLang));

      if (needsAsyncVoiceWait) {
        setIsCheckingVoices(true);
        voicePool = await waitForSpeechVoices(
          synth,
          selectedLanguageMeta.speechLang,
          requireStrictVoice,
          1000
        );
        if (speakRequestIdRef.current !== requestId) {
          return;
        }
        setAvailableVoices(voicePool);
        setIsCheckingVoices(false);
      }

      const matchingVoice = findBestSpeechVoice(
        voicePool,
        selectedLanguageMeta.speechLang
      );

      // Strictly block English fallback when Telugu or Hindi voice is absent
      if (requireStrictVoice && !matchingVoice) {
        setIsSpeaking(false);
        setTtsNotice(
          (copy.ttsMissingLanguageVoice || copy.ttsUnsupported).replaceAll(
            '{lang}',
            selectedLanguageMeta.label
          )
        );
        return;
      }

      const textToRead = prepareSpokenText(guidance, copy, language);
      if (!textToRead) {
        setIsSpeaking(false);
        return;
      }

      const utterance = new SpeechSynthesisUtterance(textToRead);
      utterance.lang = matchingVoice?.lang || selectedLanguageMeta.speechLang;
      utterance.rate = language === 'en' ? 0.96 : 0.9;
      utterance.pitch = 1;

      if (matchingVoice) {
        utterance.voice = matchingVoice;
      }

      utterance.onstart = () => {
        if (speakRequestIdRef.current === requestId) {
          setIsSpeaking(true);
        }
      };
      utterance.onend = () => {
        if (speakRequestIdRef.current === requestId) {
          setIsSpeaking(false);
        }
      };
      utterance.onerror = (event) => {
        if (speakRequestIdRef.current !== requestId) {
          return;
        }
        setIsSpeaking(false);
        const errCode = event?.error || '';
        if (errCode === 'interrupted' || errCode === 'canceled') {
          return;
        }
        if (
          language !== 'en' &&
          (errCode === 'language-unavailable' || errCode === 'voice-unavailable')
        ) {
          setTtsNotice(
            (copy.ttsMissingLanguageVoice || copy.ttsUnsupported).replaceAll(
              '{lang}',
              selectedLanguageMeta.label
            )
          );
          return;
        }
        setTtsNotice(copy.ttsPlaybackError || copy.ttsUnsupported);
      };

      const startSpeaking = () => {
        if (speakRequestIdRef.current !== requestId) return;
        setIsSpeaking(true);
        synth.speak(utterance);
      };

      if (wasActive) {
        // Brief pause prevents Chromium cancel() from aborting the new utterance
        delayedSpeakTimerRef.current = window.setTimeout(() => {
          delayedSpeakTimerRef.current = null;
          startSpeaking();
        }, 70);
      } else {
        startSpeaking();
      }
    } catch {
      if (speakRequestIdRef.current === requestId) {
        setIsCheckingVoices(false);
        setIsSpeaking(false);
        setTtsNotice(copy.ttsPlaybackError || copy.ttsUnsupported);
      }
    }
  };

  const stopSpeaking = () => {
    speakRequestIdRef.current += 1;
    if (delayedSpeakTimerRef.current) {
      window.clearTimeout(delayedSpeakTimerRef.current);
      delayedSpeakTimerRef.current = null;
    }
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    setIsCheckingVoices(false);
    setIsSpeaking(false);
  };

  const handleCopyWhatsApp = async () => {
    if (!whatsappDraft.trim()) return;
    try {
      await navigator.clipboard.writeText(whatsappDraft);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 2000);
    } catch {
      // Clipboard API may be blocked in non-HTTPS contexts
    }
  };

  if (loading) {
    return (
      <section className="guidance-state-card" role="status" aria-live="polite">
        <Loader2 size={22} className="spin-icon" aria-hidden="true" />
        <span>{copy.loadingGuidance}</span>
      </section>
    );
  }

  if (error) {
    return (
      <section className="guidance-state-card guidance-state-card--error" role="alert">
        <div className="guidance-state-card__error-body">
          <AlertCircle size={20} aria-hidden="true" />
          <div>
            <strong>{copy.errorTitle}</strong>
            <p>{error || copy.errorDefault}</p>
          </div>
        </div>
        <button type="button" className="btn-retry" onClick={onRetry}>
          <RefreshCw size={15} aria-hidden="true" />
          <span>{copy.retryButton}</span>
        </button>
      </section>
    );
  }

  if (!guidance) {
    return null;
  }

  const followUps = guidance.follow_up_questions || [];
  const hasAnyDraftAnswer = Object.keys(draftAnswers).length > 0;
  const whatsappUrl = `https://wa.me/?text=${encodeURIComponent(whatsappDraft)}`;

  return (
    <section className="panel-card guidance-card" aria-live="polite">
      <div className="guidance-card__header">
        <div className="guidance-card__title-wrap">
          <div className="guidance-card__badges">
            <span className="mode-badge">
              {guidance.mode === 'gemini' ? copy.aiModeBadge : copy.demoModeBadge}
            </span>
            <span className="verified-badge">
              {copy.lastVerifiedLabel}: {guidance.last_verified}
            </span>
          </div>
          <h2 className="guidance-card__title">{guidance.service_name}</h2>
          {guidance.department && (
            <p className="guidance-card__department">{guidance.department}</p>
          )}
        </div>

        <div className="tts-controls">
          {!isSpeaking ? (
            <button
              type="button"
              className="btn-tts"
              onClick={speakGuidance}
              disabled={isCheckingVoices}
              aria-label={isCheckingVoices ? copy.loadingVoicesButton : copy.listenButton}
            >
              {isCheckingVoices ? (
                <Loader2 size={16} className="spin-icon" aria-hidden="true" />
              ) : (
                <Volume2 size={16} aria-hidden="true" />
              )}
              <span>
                {isCheckingVoices ? copy.loadingVoicesButton : copy.listenButton}
              </span>
            </button>
          ) : (
            <button
              type="button"
              className="btn-tts btn-tts--active"
              onClick={stopSpeaking}
              aria-label={copy.stopSpeakingButton}
            >
              <Square size={14} aria-hidden="true" />
              <span>{copy.stopSpeakingButton}</span>
            </button>
          )}
          <button
            type="button"
            className="btn-tts btn-tts--secondary"
            onClick={speakGuidance}
            disabled={isCheckingVoices}
            aria-label={copy.repeatButton}
            title={copy.repeatButton}
          >
            <RotateCcw size={15} aria-hidden="true" />
            <span>{copy.repeatButton}</span>
          </button>
        </div>
      </div>

      {ttsNotice && (
        <p className="voice-fallback-notice" role="status">
          {ttsNotice}
        </p>
      )}

      {submittedQuery && (
        <p className="guidance-query-echo">
          <strong>{copy.yourQuestionLabel}:</strong> “{submittedQuery}”
        </p>
      )}

      <p className="guidance-card__explanation">{guidance.simple_explanation}</p>

      {followUps.length > 0 && (
        <div className="guidance-section guidance-followups">
          <div className="guidance-section__heading">
            <HelpCircle size={17} aria-hidden="true" />
            <h3>{copy.followUpTitle}</h3>
          </div>
          {guidance.follow_up_hint && (
            <p className="guidance-followups__hint">{guidance.follow_up_hint}</p>
          )}

          <div className="followup-list">
            {followUps.map((q) => (
              <div key={q.id} className="followup-item">
                <p className="followup-item__question">{q.question}</p>
                <div className="followup-options" role="radiogroup" aria-label={q.question}>
                  {q.options.map((opt) => {
                    const isChecked = draftAnswers[q.id] === opt.value;
                    return (
                      <button
                        key={opt.value}
                        type="button"
                        role="radio"
                        aria-checked={isChecked}
                        onClick={() =>
                          setDraftAnswers((prev) => ({ ...prev, [q.id]: opt.value }))
                        }
                        className={`followup-pill ${isChecked ? 'followup-pill--active' : ''}`}
                      >
                        {opt.label}
                      </button>
                    );
                  })}
                </div>
              </div>
            ))}
          </div>

          <button
            type="button"
            className="btn-update-checklist"
            disabled={!hasAnyDraftAnswer}
            onClick={() => onApplyFollowUps(draftAnswers)}
          >
            <CheckCircle2 size={16} aria-hidden="true" />
            <span>{copy.updateChecklistButton}</span>
          </button>
        </div>
      )}

      {guidance.information_needed?.length > 0 && (
        <div className="guidance-section">
          <div className="guidance-section__heading">
            <CheckCircle2 size={17} aria-hidden="true" />
            <h3>{copy.infoNeededTitle}</h3>
          </div>
          <ul className="guidance-bullets">
            {guidance.information_needed.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
      )}

      {guidance.document_checklist?.length > 0 && (
        <div className="guidance-section">
          <div className="guidance-section__heading">
            <FileCheck2 size={17} aria-hidden="true" />
            <h3>{copy.documentsTitle}</h3>
          </div>
          <ul className="checklist-list">
            {guidance.document_checklist.map((doc) => (
              <li key={doc.name} className="checklist-item">
                <div className="checklist-item__top">
                  <strong className="checklist-item__name">{doc.name}</strong>
                  <span className={`doc-status doc-status--${doc.status}`}>
                    {doc.status_label}
                  </span>
                </div>
                {doc.note && <p className="checklist-item__note">{doc.note}</p>}
              </li>
            ))}
          </ul>
        </div>
      )}

      {guidance.official_steps?.length > 0 && (
        <div className="guidance-section">
          <div className="guidance-section__heading">
            <CheckCircle2 size={17} aria-hidden="true" />
            <h3>{copy.stepsTitle}</h3>
          </div>
          <ol className="guidance-steps">
            {guidance.official_steps.map((step) => (
              <li key={step}>{step}</li>
            ))}
          </ol>
        </div>
      )}

      <div className="guidance-accuracy-box">
        <div className="guidance-accuracy-box__row">
          <ShieldAlert size={17} aria-hidden="true" />
          <div>
            <strong>{copy.feesTimelineTitle}</strong>
            <p>{guidance.fees_and_timeline_note}</p>
          </div>
        </div>

        {guidance.requires_confirmation?.length > 0 && (
          <div className="guidance-confirm-list">
            <strong>{copy.requiresConfirmationTitle}:</strong>
            <ul>
              {guidance.requires_confirmation.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </div>
        )}

        <div className="guidance-sources">
          <span>
            {copy.officialSourceLabel}:{' '}
            <a
              href={guidance.official_source_url}
              target="_blank"
              rel="noopener noreferrer"
            >
              {guidance.official_source_url}
              <ExternalLink size={12} aria-hidden="true" />
            </a>
          </span>
          {guidance.secondary_source_url && (
            <span>
              <a
                href={guidance.secondary_source_url}
                target="_blank"
                rel="noopener noreferrer"
              >
                {guidance.secondary_source_url}
                <ExternalLink size={12} aria-hidden="true" />
              </a>
            </span>
          )}
        </div>
      </div>

      <div className="whatsapp-box">
        <div className="whatsapp-box__header">
          <MessageSquareShare size={18} aria-hidden="true" />
          <div>
            <h3>{copy.whatsappTitle}</h3>
            <p>{copy.whatsappHint}</p>
          </div>
        </div>

        <textarea
          className="whatsapp-box__textarea"
          rows={7}
          value={whatsappDraft}
          onChange={(e) => setWhatsappDraft(e.target.value)}
          aria-label={copy.whatsappTitle}
        />

        <div className="whatsapp-box__actions">
          <a
            href={whatsappUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn-whatsapp-open"
          >
            <MessageSquareShare size={16} aria-hidden="true" />
            <span>{copy.openWhatsAppButton}</span>
            <ExternalLink size={14} aria-hidden="true" />
          </a>

          <button
            type="button"
            className="btn-whatsapp-copy"
            onClick={handleCopyWhatsApp}
          >
            {copied ? <Check size={15} aria-hidden="true" /> : <Copy size={15} aria-hidden="true" />}
            <span>{copied ? copy.copiedLabel : copy.copyMessageButton}</span>
          </button>
        </div>
      </div>

      <FeedbackSection
        institutionId={guidance.institution_id}
        serviceId={guidance.matched_service_id}
        language={language}
        copy={copy}
      />
    </section>
  );
}
