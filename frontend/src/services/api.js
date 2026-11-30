const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'
).replace(/\/+$/, '');

export async function fetchGuidance({
  query,
  institution,
  branch,
  language,
  serviceId = null,
  followUpAnswers = {},
  timeoutMs = 10000,
}) {
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), timeoutMs);

  try {
    const response = await fetch(`${API_BASE_URL}/api/guidance`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        query,
        institution,
        branch,
        language,
        service_id: serviceId,
        follow_up_answers: followUpAnswers,
      }),
      signal: controller.signal,
    });

    const data = await response.json().catch(() => null);

    if (!response.ok) {
      const detail =
        (data && typeof data.detail === 'string' && data.detail) ||
        `Request failed (${response.status})`;
      throw new Error(detail);
    }

    return data;
  } catch (err) {
    if (err.name === 'AbortError') {
      throw new Error('Request timed out while contacting the Vaaradhi guidance server.');
    }
    throw err;
  } finally {
    window.clearTimeout(timer);
  }
}

export async function submitFeedback({
  institutionId,
  serviceId = null,
  language,
  wasHelpful,
  checklistAccurate,
  rating,
  suggestions = '',
  timeoutMs = 10000,
}) {
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), timeoutMs);

  try {
    const response = await fetch(`${API_BASE_URL}/api/feedback`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        institution_id: institutionId,
        service_id: serviceId,
        language,
        was_helpful: wasHelpful,
        checklist_accurate: checklistAccurate,
        rating,
        suggestions,
      }),
      signal: controller.signal,
    });

    const data = await response.json().catch(() => null);

    if (!response.ok) {
      const detail =
        (data && typeof data.detail === 'string' && data.detail) ||
        `Feedback submission failed (${response.status})`;
      throw new Error(detail);
    }

    return data;
  } catch (err) {
    if (err.name === 'AbortError') {
      throw new Error('Feedback request timed out.');
    }
    throw err;
  } finally {
    window.clearTimeout(timer);
  }
}
