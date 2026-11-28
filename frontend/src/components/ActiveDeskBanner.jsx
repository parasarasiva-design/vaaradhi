import { Building2, Compass, Landmark, Mail, MapPin } from 'lucide-react';

const ICON_MAP = {
  building: Building2,
  landmark: Landmark,
  mail: Mail,
  compass: Compass,
};

export function ActiveDeskBanner({
  institution,
  branch,
  onBranchChange,
  language,
  copy,
}) {
  const Icon = ICON_MAP[institution.icon] || Building2;
  const datalistId = `branch-options-${institution.id}`;

  return (
    <section
      className="active-desk-banner"
      style={{ '--inst-accent': institution.accent }}
      aria-label={copy.activeDeskLabel}
    >
      <div className="active-desk-banner__left">
        <span className="active-desk-banner__badge" aria-hidden="true">
          <Icon size={20} />
        </span>
        <div className="active-desk-banner__info">
          <span className="active-desk-banner__eyebrow">{copy.activeDeskLabel}</span>
          <strong className="active-desk-banner__name">
            {institution.name[language]}
          </strong>
        </div>
      </div>

      <div className="active-desk-banner__location-field">
        <label htmlFor="desk-branch-input" className="location-field__label">
          <MapPin size={14} aria-hidden="true" />
          <span>{copy.branchLabel}</span>
        </label>
        <input
          id="desk-branch-input"
          type="text"
          list={datalistId}
          className="location-field__input"
          value={branch}
          onChange={(e) => onBranchChange(e.target.value)}
          placeholder={copy.branchPlaceholder}
          autoComplete="off"
        />
        <datalist id={datalistId}>
          {institution.branches.map((branchOption) => (
            <option key={branchOption} value={branchOption} />
          ))}
        </datalist>
      </div>
    </section>
  );
}
