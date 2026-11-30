import { useState } from 'react';
import { CheckCircle2, Loader2, MessageSquareHeart, Star } from 'lucide-react';
import { submitFeedback } from '../services/api';

export function FeedbackSection({
  institutionId,
  serviceId,
  language,
  copy,
}) {
  const [wasHelpful, setWasHelpful] = useState('');
  const [checklistAccurate, setChecklistAccurate] = useState('');
  const [rating, setRating] = useState(0);
  const [suggestions, setSuggestions] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [errorMsg, setErrorMsg] = useState('');
  const [confirmationMsg, setConfirmationMsg] = useState('');

  const canSubmit =
    Boolean(wasHelpful) && Boolean(checklistAccurate) && rating >= 1 && !submitting;

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!canSubmit) return;

    setSubmitting(true);
    setErrorMsg('');

    try {
      const res = await submitFeedback({
        institutionId,
        serviceId,
        language,
        wasHelpful,
        checklistAccurate,
        rating,
        suggestions,
      });
      setConfirmationMsg(res.message || copy.feedbackSuccessDefault);
    } catch (err) {
      setErrorMsg(err?.message || copy.feedbackErrorDefault);
    } finally {
      setSubmitting(false);
    }
  };

  if (confirmationMsg) {
    return (
      <div className="feedback-box feedback-box--done" role="status" aria-live="polite">
        <div className="feedback-box__success">
          <CheckCircle2 size={20} aria-hidden="true" />
          <div>
            <strong>{copy.feedbackSuccessTitle}</strong>
            <p>{confirmationMsg}</p>
          </div>
        </div>
      </div>
    );
  }

  const helpfulOptions = [
    { value: 'yes', label: copy.feedbackYes },
    { value: 'partially', label: copy.feedbackPartially },
    { value: 'no', label: copy.feedbackNo },
  ];

  const accuracyOptions = [
    { value: 'yes', label: copy.feedbackYes },
    { value: 'partially', label: copy.feedbackPartially },
    { value: 'no', label: copy.feedbackNo },
    { value: 'unsure', label: copy.feedbackUnsure },
  ];

  return (
    <form className="feedback-box" onSubmit={handleSubmit} aria-labelledby="feedback-heading">
      <div className="feedback-box__header">
        <MessageSquareHeart size={18} aria-hidden="true" />
        <div>
          <h3 id="feedback-heading">{copy.feedbackTitle}</h3>
          <p>{copy.feedbackSubtitle}</p>
        </div>
      </div>

      <div className="feedback-grid">
        <div className="feedback-field">
          <p className="feedback-field__label">{copy.feedbackHelpfulLabel}</p>
          <div className="feedback-pills" role="radiogroup" aria-label={copy.feedbackHelpfulLabel}>
            {helpfulOptions.map((opt) => (
              <button
                key={opt.value}
                type="button"
                role="radio"
                aria-checked={wasHelpful === opt.value}
                onClick={() => setWasHelpful(opt.value)}
                className={`followup-pill ${wasHelpful === opt.value ? 'followup-pill--active' : ''}`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        <div className="feedback-field">
          <p className="feedback-field__label">{copy.feedbackAccurateLabel}</p>
          <div className="feedback-pills" role="radiogroup" aria-label={copy.feedbackAccurateLabel}>
            {accuracyOptions.map((opt) => (
              <button
                key={opt.value}
                type="button"
                role="radio"
                aria-checked={checklistAccurate === opt.value}
                onClick={() => setChecklistAccurate(opt.value)}
                className={`followup-pill ${checklistAccurate === opt.value ? 'followup-pill--active' : ''}`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        <div className="feedback-field">
          <p className="feedback-field__label">{copy.feedbackRatingLabel}</p>
          <div className="star-rating" role="radiogroup" aria-label={copy.feedbackRatingLabel}>
            {[1, 2, 3, 4, 5].map((starValue) => {
              const isSelected = starValue <= rating;
              return (
                <button
                  key={starValue}
                  type="button"
                  role="radio"
                  aria-checked={rating === starValue}
                  aria-label={`${starValue} / 5`}
                  onClick={() => setRating(starValue)}
                  className={`star-btn ${isSelected ? 'star-btn--active' : ''}`}
                >
                  <Star
                    size={20}
                    fill={isSelected ? 'currentColor' : 'none'}
                    aria-hidden="true"
                  />
                </button>
              );
            })}
            {rating > 0 && (
              <span className="star-rating__text">{rating} / 5</span>
            )}
          </div>
        </div>

        <div className="feedback-field">
          <label htmlFor="feedback-suggestions" className="feedback-field__label">
            {copy.feedbackSuggestionsLabel}
          </label>
          <textarea
            id="feedback-suggestions"
            className="feedback-textarea"
            rows={2}
            maxLength={500}
            value={suggestions}
            onChange={(e) => setSuggestions(e.target.value)}
            placeholder={copy.feedbackSuggestionsPlaceholder}
          />
        </div>
      </div>

      {errorMsg && (
        <p className="feedback-error" role="alert">
          {errorMsg}
        </p>
      )}

      <div className="feedback-box__footer">
        <span className="feedback-privacy-note">{copy.feedbackPrivacyNote}</span>
        <button type="submit" className="btn-submit-feedback" disabled={!canSubmit}>
          {submitting && <Loader2 size={15} className="spin-icon" aria-hidden="true" />}
          <span>{copy.feedbackSubmitButton}</span>
        </button>
      </div>
    </form>
  );
}
