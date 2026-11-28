import { Building2, Compass, Landmark, Mail } from 'lucide-react';

const ICON_MAP = {
  building: Building2,
  landmark: Landmark,
  mail: Mail,
  compass: Compass,
};

export function InstitutionSelector({
  institutions,
  selectedId,
  onSelectInstitution,
  language,
  copy,
}) {
  return (
    <section className="panel-card" aria-labelledby="institution-heading">
      <div className="panel-card__header">
        <h2 id="institution-heading" className="panel-card__title">
          {copy.selectInstitutionTitle}
        </h2>
        <p className="panel-card__hint">{copy.selectInstitutionHint}</p>
      </div>

      <div className="institution-list" role="radiogroup" aria-labelledby="institution-heading">
        {institutions.map((inst) => {
          const Icon = ICON_MAP[inst.icon] || Building2;
          const isSelected = inst.id === selectedId;
          return (
            <button
              key={inst.id}
              type="button"
              role="radio"
              aria-checked={isSelected}
              onClick={() => onSelectInstitution(inst.id)}
              className={`institution-item ${isSelected ? 'institution-item--selected' : ''}`}
              style={{ '--inst-accent': inst.accent }}
            >
              <span className="institution-item__icon" aria-hidden="true">
                <Icon size={20} />
              </span>
              <span className="institution-item__body">
                <span className="institution-item__name">{inst.name[language]}</span>
                <span className="institution-item__desc">{inst.shortDesc[language]}</span>
              </span>
            </button>
          );
        })}
      </div>
    </section>
  );
}
