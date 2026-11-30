import { useEffect, useState } from 'react';
import { INSTITUTIONS, UI_COPY } from './data/civicData';
import { fetchGuidance } from './services/api';
import { Header } from './components/Header';
import { InstitutionSelector } from './components/InstitutionSelector';
import { ActiveDeskBanner, CUSTOM_BRANCH_VALUE } from './components/ActiveDeskBanner';
import { VoiceDeskCenter } from './components/VoiceDeskCenter';
import { DynamicServicesPanel } from './components/DynamicServicesPanel';
import { GuidanceResponseCard } from './components/GuidanceResponseCard';
import { Footer } from './components/Footer';
import './App.css';

const THEME_STORAGE_KEY = 'vaaradhi_theme';

const INITIAL_BRANCH_SELECTIONS = Object.fromEntries(
  INSTITUTIONS.map((inst) => [
    inst.id,
    {
      mode: 'preset',
      branchId: inst.branches[0].id,
      customText: '',
    },
  ])
);

function getInitialTheme() {
  try {
    const saved = window.localStorage.getItem(THEME_STORAGE_KEY);
    if (saved === 'light' || saved === 'dark') {
      return saved;
    }
  } catch {
    // Ignore storage access errors and fall back to light mode
  }
  return 'light';
}

function resolveBranchLabel(institution, selection, language, copy) {
  if (!selection) {
    return institution.branches[0].label[language];
  }
  if (selection.mode === 'custom') {
    return selection.customText.trim() || copy.otherLocationOption;
  }
  const found =
    institution.branches.find((b) => b.id === selection.branchId) ||
    institution.branches[0];
  return found.label[language];
}

export default function App() {
  const [theme, setTheme] = useState(getInitialTheme);
  const [language, setLanguage] = useState('en');
  const [selectedInstitutionId, setSelectedInstitutionId] = useState(INSTITUTIONS[0].id);
  const [branchSelectionByInstitution, setBranchSelectionByInstitution] = useState(
    INITIAL_BRANCH_SELECTIONS
  );
  const [queryText, setQueryText] = useState('');
  const [submittedQuery, setSubmittedQuery] = useState('');
  const [selectedServiceId, setSelectedServiceId] = useState(null);
  const [guidance, setGuidance] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [lastRequest, setLastRequest] = useState(null);

  const copy = UI_COPY[language] || UI_COPY.en;
  const activeInstitution =
    INSTITUTIONS.find((inst) => inst.id === selectedInstitutionId) || INSTITUTIONS[0];
  const activeBranchSelection =
    branchSelectionByInstitution[activeInstitution.id] ||
    INITIAL_BRANCH_SELECTIONS[activeInstitution.id];
  const activeBranchLabel = resolveBranchLabel(
    activeInstitution,
    activeBranchSelection,
    language,
    copy
  );

  useEffect(() => {
    document.documentElement.lang = language;
  }, [language]);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    try {
      window.localStorage.setItem(THEME_STORAGE_KEY, theme);
    } catch {
      // Ignore storage write failures in restricted browsing modes
    }
  }, [theme]);

  const requestGuidance = async ({
    query,
    institutionId = activeInstitution.id,
    branch = activeBranchLabel,
    lang = language,
    serviceId = selectedServiceId,
    followUpAnswers = {},
  }) => {
    const requestPayload = {
      query,
      institution: institutionId,
      branch,
      language: lang,
      serviceId,
      followUpAnswers,
    };

    setLastRequest(requestPayload);
    setSubmittedQuery(query);
    setLoading(true);
    setError('');

    try {
      const data = await fetchGuidance(requestPayload);
      setGuidance(data);
    } catch (err) {
      setGuidance(null);
      setError(err?.message || copy.errorDefault);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleTheme = () => {
    setTheme((prev) => (prev === 'dark' ? 'light' : 'dark'));
  };

  const handleLanguageChange = (nextLang) => {
    const nextCopy = UI_COPY[nextLang] || UI_COPY.en;
    const nextBranchLabel = resolveBranchLabel(
      activeInstitution,
      activeBranchSelection,
      nextLang,
      nextCopy
    );

    let nextQuery = lastRequest?.query || queryText;
    if (selectedServiceId) {
      const matchedService = activeInstitution.services.find(
        (svc) => svc.id === selectedServiceId
      );
      if (matchedService) {
        const localizedPrompt = matchedService.sampleQuestion[nextLang];
        setQueryText(localizedPrompt);
        nextQuery = localizedPrompt;
      }
    }

    setLanguage(nextLang);

    if (lastRequest && guidance) {
      requestGuidance({
        ...lastRequest,
        query: nextQuery,
        institutionId: activeInstitution.id,
        branch: nextBranchLabel,
        lang: nextLang,
        serviceId: guidance.matched_service_id || selectedServiceId,
      });
    }
  };

  const handleSelectInstitution = (institutionId) => {
    setSelectedInstitutionId(institutionId);
    setSelectedServiceId(null);
    setSubmittedQuery('');
    setGuidance(null);
    setError('');
    setLastRequest(null);
  };

  const handleSelectPresetBranch = (value) => {
    const nextSelection =
      value === CUSTOM_BRANCH_VALUE
        ? {
            ...activeBranchSelection,
            mode: 'custom',
          }
        : {
            ...activeBranchSelection,
            mode: 'preset',
            branchId: value,
          };

    setBranchSelectionByInstitution((prev) => ({
      ...prev,
      [activeInstitution.id]: nextSelection,
    }));

    if (lastRequest && guidance) {
      const nextBranchLabel = resolveBranchLabel(
        activeInstitution,
        nextSelection,
        language,
        copy
      );
      requestGuidance({
        ...lastRequest,
        institutionId: activeInstitution.id,
        branch: nextBranchLabel,
        lang: language,
      });
    }
  };

  const handleCustomBranchChange = (customText) => {
    setBranchSelectionByInstitution((prev) => ({
      ...prev,
      [activeInstitution.id]: {
        ...activeBranchSelection,
        mode: 'custom',
        customText,
      },
    }));
  };

  const handleSelectService = (service) => {
    const prompt = service.sampleQuestion[language];
    setSelectedServiceId(service.id);
    setQueryText(prompt);
    requestGuidance({
      query: prompt,
      branch: activeBranchLabel,
      serviceId: service.id,
      followUpAnswers: {},
    });
  };

  const handleSubmitQuery = (text) => {
    requestGuidance({
      query: text,
      branch: activeBranchLabel,
      serviceId: selectedServiceId,
      followUpAnswers: {},
    });
  };

  const handleApplyFollowUps = (followUpAnswers) => {
    if (!lastRequest) return;
    requestGuidance({
      query: lastRequest.query,
      institutionId: activeInstitution.id,
      branch: activeBranchLabel,
      lang: language,
      serviceId: guidance?.matched_service_id || selectedServiceId,
      followUpAnswers,
    });
  };

  const handleRetry = () => {
    if (!lastRequest) return;
    requestGuidance({
      ...lastRequest,
      institutionId: activeInstitution.id,
      branch: activeBranchLabel,
      lang: language,
    });
  };

  const handleClearQuery = () => {
    setQueryText('');
    setSubmittedQuery('');
    setSelectedServiceId(null);
    setGuidance(null);
    setError('');
    setLastRequest(null);
  };

  return (
    <div className="app-shell">
      <Header
        language={language}
        onLanguageChange={handleLanguageChange}
        theme={theme}
        onToggleTheme={handleToggleTheme}
        copy={copy}
      />

      <main className="desk-main">
        <div className="desk-grid">
          <aside className="desk-grid__sidebar">
            <InstitutionSelector
              institutions={INSTITUTIONS}
              selectedId={activeInstitution.id}
              onSelectInstitution={handleSelectInstitution}
              language={language}
              copy={copy}
            />
          </aside>

          <div className="desk-grid__workspace">
            <ActiveDeskBanner
              institution={activeInstitution}
              branchSelection={activeBranchSelection}
              onSelectPresetBranch={handleSelectPresetBranch}
              onCustomBranchChange={handleCustomBranchChange}
              language={language}
              copy={copy}
            />

            <VoiceDeskCenter
              language={language}
              copy={copy}
              queryText={queryText}
              onQueryTextChange={(val) => {
                setQueryText(val);
                if (selectedServiceId) setSelectedServiceId(null);
              }}
              onSubmitQuery={handleSubmitQuery}
              onClearQuery={handleClearQuery}
            />

            <GuidanceResponseCard
              key={
                guidance
                  ? `${guidance.matched_service_id || guidance.institution_id}-${guidance.language}-${guidance.branch}-${guidance.whatsapp_message?.length || 0}-${(guidance.follow_up_questions || []).map((q) => q.selected_value || '').join('|')}`
                  : 'guidance-empty'
              }
              guidance={guidance}
              submittedQuery={submittedQuery}
              loading={loading}
              error={error}
              onRetry={handleRetry}
              onApplyFollowUps={handleApplyFollowUps}
              language={language}
              copy={copy}
            />

            <DynamicServicesPanel
              institution={activeInstitution}
              language={language}
              copy={copy}
              onSelectService={handleSelectService}
              selectedServiceId={selectedServiceId}
            />
          </div>
        </div>
      </main>

      <Footer copy={copy} />
    </div>
  );
}
