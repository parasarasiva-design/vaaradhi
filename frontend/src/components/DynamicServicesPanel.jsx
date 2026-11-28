import { ArrowRight, FileText } from 'lucide-react';

export function DynamicServicesPanel({
  institution,
  language,
  copy,
  onSelectService,
  selectedServiceId,
}) {
  return (
    <section className="panel-card services-panel" aria-labelledby="services-heading">
      <div className="panel-card__header">
        <div>
          <h2 id="services-heading" className="panel-card__title">
            {copy.servicesHeading}{' '}
            <span className="services-panel__inst-name">
              {institution.name[language]}
            </span>
          </h2>
          <p className="panel-card__hint">{copy.servicesSubheading}</p>
        </div>
      </div>

      <div className="services-grid">
        {institution.services.map((service) => {
          const isSelected = selectedServiceId === service.id;
          return (
            <button
              key={service.id}
              type="button"
              onClick={() => onSelectService(service)}
              className={`service-card ${isSelected ? 'service-card--selected' : ''}`}
            >
              <div className="service-card__top">
                <span className="service-card__tag">
                  <FileText size={13} aria-hidden="true" />
                  {copy.docsTag}
                </span>
                <ArrowRight size={16} className="service-card__arrow" aria-hidden="true" />
              </div>
              <h3 className="service-card__title">{service.title[language]}</h3>
              <p className="service-card__summary">{service.summary[language]}</p>
            </button>
          );
        })}
      </div>
    </section>
  );
}
