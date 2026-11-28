import { Globe, Moon, Sun } from 'lucide-react';
import { LANGUAGES } from '../data/civicData';
import { VaaradhiLogo } from './VaaradhiLogo';

export function Header({ language, onLanguageChange, theme, onToggleTheme, copy }) {
  const isDark = theme === 'dark';

  return (
    <header className="desk-header">
      <div className="desk-header__civic-bar" aria-hidden="true">
        <span className="civic-bar__saffron" />
        <span className="civic-bar__neutral" />
        <span className="civic-bar__green" />
      </div>

      <div className="desk-header__inner">
        <div className="brand-block">
          <VaaradhiLogo size={42} />
          <div className="brand-block__text">
            <span className="brand-block__name">VAARADHI</span>
            <p className="brand-block__tagline">{copy.brandTagline}</p>
          </div>
        </div>

        <div className="header-controls">
          <nav className="language-switcher" aria-label={copy.languageLabel}>
            <span className="language-switcher__label" aria-hidden="true">
              <Globe size={16} />
            </span>
            <div
              className="language-switcher__group"
              role="group"
              aria-label={copy.languageLabel}
            >
              {LANGUAGES.map((lang) => {
                const isActive = language === lang.code;
                return (
                  <button
                    key={lang.code}
                    type="button"
                    onClick={() => onLanguageChange(lang.code)}
                    className={`lang-pill ${isActive ? 'lang-pill--active' : ''}`}
                    aria-pressed={isActive}
                    lang={lang.code}
                  >
                    {lang.nativeLabel}
                  </button>
                );
              })}
            </div>
          </nav>

          <button
            type="button"
            onClick={onToggleTheme}
            className="theme-toggle"
            aria-label={isDark ? copy.themeToggleToLight : copy.themeToggleToDark}
            aria-pressed={isDark}
            title={isDark ? copy.themeToggleToLight : copy.themeToggleToDark}
          >
            {isDark ? <Sun size={16} aria-hidden="true" /> : <Moon size={16} aria-hidden="true" />}
            <span>{isDark ? copy.lightLabel : copy.darkLabel}</span>
          </button>
        </div>
      </div>
    </header>
  );
}
