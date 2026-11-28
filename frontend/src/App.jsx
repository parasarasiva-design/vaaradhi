import { useEffect, useState } from 'react';
import { INSTITUTIONS, UI_COPY } from './data/civicData';
import { Header } from './components/Header';
import { InstitutionSelector } from './components/InstitutionSelector';
import { ActiveDeskBanner } from './components/ActiveDeskBanner';
import { VoiceDeskCenter } from './components/VoiceDeskCenter';
import { DynamicServicesPanel } from './components/DynamicServicesPanel';
import { Footer } from './components/Footer';
import './App.css';

const THEME_STORAGE_KEY = 'vaaradhi_theme';

const INITIAL_BRANCHES = Object.fromEntries(
  INSTITUTIONS.map((inst) => [inst.id, inst.branches[0]])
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

export default function App() {
  const [theme, setTheme] = useState(getInitialTheme);
  const [language, setLanguage] = useState('en');
  const [selectedInstitutionId, setSelectedInstitutionId] = useState(INSTITUTIONS[0].id);
  const [branchByInstitution, setBranchByInstitution] = useState(INITIAL_BRANCHES);
  const [queryText, setQueryText] = useState('');
  const [submittedQuery, setSubmittedQuery] = useState('');
  const [selectedServiceId, setSelectedServiceId] = useState(null);

  const copy = UI_COPY[language] || UI_COPY.en;
  const activeInstitution =
    INSTITUTIONS.find((inst) => inst.id === selectedInstitutionId) || INSTITUTIONS[0];
  const activeBranch = branchByInstitution[activeInstitution.id] ?? activeInstitution.branches[0];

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

  const handleToggleTheme = () => {
    setTheme((prev) => (prev === 'dark' ? 'light' : 'dark'));
  };

  const handleSelectInstitution = (institutionId) => {
    setSelectedInstitutionId(institutionId);
    setSelectedServiceId(null);
    setSubmittedQuery('');
  };

  const handleBranchChange = (nextBranch) => {
    setBranchByInstitution((prev) => ({
      ...prev,
      [activeInstitution.id]: nextBranch,
    }));
  };

  const handleSelectService = (service) => {
    const prompt = service.sampleQuestion[language];
    setSelectedServiceId(service.id);
    setQueryText(prompt);
    setSubmittedQuery(prompt);
  };

  const handleSubmitQuery = (text) => {
    setSubmittedQuery(text);
  };

  const handleClearQuery = () => {
    setQueryText('');
    setSubmittedQuery('');
    setSelectedServiceId(null);
  };

  return (
    <div className="app-shell">
      <Header
        language={language}
        onLanguageChange={setLanguage}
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
              branch={activeBranch}
              onBranchChange={handleBranchChange}
              language={language}
              copy={copy}
            />

            <VoiceDeskCenter
              institution={activeInstitution}
              language={language}
              copy={copy}
              queryText={queryText}
              onQueryTextChange={(val) => {
                setQueryText(val);
                if (selectedServiceId) setSelectedServiceId(null);
              }}
              submittedQuery={submittedQuery}
              onSubmitQuery={handleSubmitQuery}
              onClearQuery={handleClearQuery}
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
