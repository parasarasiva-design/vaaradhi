import { useEffect, useRef, useState } from 'react';
import { CheckCircle2, Mic, MicOff, Send, X } from 'lucide-react';
import { LANGUAGES } from '../data/civicData';

export function VoiceDeskCenter({
  institution,
  language,
  copy,
  queryText,
  onQueryTextChange,
  submittedQuery,
  onSubmitQuery,
  onClearQuery,
}) {
  const [isListening, setIsListening] = useState(false);
  const [voiceFallback, setVoiceFallback] = useState(false);
  const recognitionRef = useRef(null);

  const selectedLanguageMeta =
    LANGUAGES.find((item) => item.code === language) || LANGUAGES[0];

  useEffect(() => {
    return () => {
      if (recognitionRef.current) {
        recognitionRef.current.stop();
        recognitionRef.current = null;
      }
    };
  }, []);

  const stopListening = () => {
    if (recognitionRef.current) {
      recognitionRef.current.stop();
      recognitionRef.current = null;
    }
    setIsListening(false);
  };

  const handleMicToggle = () => {
    if (isListening) {
      stopListening();
      return;
    }

    const SpeechRecognition =
      typeof window !== 'undefined' &&
      (window.SpeechRecognition || window.webkitSpeechRecognition);

    if (!SpeechRecognition) {
      setVoiceFallback(true);
      setIsListening(true);
      return;
    }

    try {
      const recognition = new SpeechRecognition();
      recognition.lang = selectedLanguageMeta.speechLang;
      recognition.interimResults = true;
      recognition.maxAlternatives = 1;

      recognition.onresult = (event) => {
        let transcript = '';
        for (let i = 0; i < event.results.length; i += 1) {
          transcript += event.results[i][0].transcript;
        }
        onQueryTextChange(transcript);
        if (event.results[event.results.length - 1].isFinal && transcript.trim()) {
          onSubmitQuery(transcript.trim());
        }
      };

      recognition.onerror = () => {
        setVoiceFallback(true);
        setIsListening(false);
        recognitionRef.current = null;
      };

      recognition.onend = () => {
        setIsListening(false);
        recognitionRef.current = null;
      };

      recognitionRef.current = recognition;
      setVoiceFallback(false);
      setIsListening(true);
      recognition.start();
    } catch {
      setVoiceFallback(true);
      setIsListening(false);
    }
  };

  const handleFormSubmit = (e) => {
    e.preventDefault();
    const trimmed = queryText.trim();
    if (!trimmed) return;
    onSubmitQuery(trimmed);
  };

  return (
    <section className="voice-desk-card" aria-labelledby="service-centre-heading">
      <div className="voice-desk-card__hero">
        <h1 id="service-centre-heading" className="voice-desk-card__heading">
          {copy.welcomeHeading}
        </h1>
        <p className="voice-desk-card__subtitle">{copy.welcomeSubtitle}</p>
      </div>

      <div className="voice-desk-stage">
        <p className="voice-desk-stage__prompt">{copy.howCanIHelp}</p>

        <div className={`mic-ring ${isListening ? 'mic-ring--listening' : ''}`}>
          <button
            type="button"
            onClick={handleMicToggle}
            className={`mic-button ${isListening ? 'mic-button--listening' : ''}`}
            aria-pressed={isListening}
            aria-label={isListening ? copy.listeningNow : copy.speakNow}
          >
            <span className="mic-button__icon" aria-hidden="true">
              {isListening ? <MicOff size={34} /> : <Mic size={34} />}
            </span>
            <span className="mic-button__label">
              {isListening ? copy.listeningNow : copy.speakNow}
            </span>
          </button>
        </div>

        <p className="voice-desk-stage__hint" aria-live="polite">
          {isListening ? copy.voiceListeningHint : copy.voiceSubhint}
        </p>

        {voiceFallback && (
          <p className="voice-fallback-notice" role="status">
            {copy.voiceFallbackNotice}
          </p>
        )}
      </div>

      <form className="text-fallback-form" onSubmit={handleFormSubmit}>
        <label htmlFor="citizen-query-input" className="text-fallback-form__label">
          {copy.orTypeBelow}
        </label>
        <div className="text-fallback-form__controls">
          <input
            id="citizen-query-input"
            type="text"
            className="text-fallback-form__input"
            value={queryText}
            onChange={(e) => onQueryTextChange(e.target.value)}
            placeholder={copy.textInputPlaceholder}
            aria-label={copy.textInputLabel}
          />
          {queryText && (
            <button
              type="button"
              className="btn-clear-input"
              onClick={onClearQuery}
              aria-label={copy.clearButton}
              title={copy.clearButton}
            >
              <X size={18} aria-hidden="true" />
            </button>
          )}
          <button
            type="submit"
            className="btn-ask-desk"
            disabled={!queryText.trim()}
          >
            <Send size={17} aria-hidden="true" />
            <span>{copy.askButton}</span>
          </button>
        </div>
      </form>

      {submittedQuery && (
        <div className="query-preview-card" role="status" aria-live="polite">
          <div className="query-preview-card__header">
            <CheckCircle2 size={18} aria-hidden="true" />
            <strong>{copy.queryPreviewTitle}</strong>
          </div>
          <p className="query-preview-card__note">{copy.queryPreviewNote}</p>
          <dl className="query-preview-card__meta">
            <div>
              <dt>{copy.institutionWord}</dt>
              <dd>{institution.name[language]}</dd>
            </div>
            <div>
              <dt>{copy.languageWord}</dt>
              <dd>{selectedLanguageMeta.nativeLabel}</dd>
            </div>
            <div className="query-preview-card__question">
              <dt>{copy.questionWord}</dt>
              <dd>“{submittedQuery}”</dd>
            </div>
          </dl>
        </div>
      )}
    </section>
  );
}
