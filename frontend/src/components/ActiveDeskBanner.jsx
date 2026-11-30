import { Building2, Compass, Landmark, Mail, MapPin } from 'lucide-react';

const ICON_MAP = {
  building: Building2,
  landmark: Landmark,
  mail: Mail,
  compass: Compass,
};

export const CUSTOM_BRANCH_VALUE = '__custom__';

export function ActiveDeskBanner({
  institution,
  branchSelection,
  onSelectPresetBranch,
  onCustomBranchChange,
  language,
  copy,
}) {
  const Icon = ICON_MAP[institution.icon] || Building2;
  const selectValue =
    branchSelection.mode === 'custom'
      ? CUSTOM_BRANCH_VALUE
      : branchSelection.branchId;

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
        <label htmlFor="desk-branch-select" className="location-field__label">
          <MapPin size={14} aria-hidden="true" />
          <span>{copy.branchLabel}</span>
        </label>

        <div className="location-field__controls">
          <select
            id="desk-branch-select"
            className="location-field__select"
            value={selectValue}
            onChange={(e) => onSelectPresetBranch(e.target.value)}
          >
            {institution.branches.map((branchOption) => (
              <option key={branchOption.id} value={branchOption.id}>
                {branchOption.label[language]}
              </option>
            ))}
            <option value={CUSTOM_BRANCH_VALUE}>{copy.otherLocationOption}</option>
          </select>

          {branchSelection.mode === 'custom' && (
            <input
              id="desk-branch-custom-input"
              type="text"
              className="location-field__input"
              value={branchSelection.customText}
              onChange={(e) => onCustomBranchChange(e.target.value)}
              placeholder={copy.customBranchPlaceholder}
              aria-label={copy.customBranchPlaceholder}
            />
          )}

          <p className="location-field__note">{copy.branchDemoNote}</p>
        </div>
      </div>
    </section>
  );
}
