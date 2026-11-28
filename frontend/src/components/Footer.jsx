import { Info } from 'lucide-react';

export function Footer({ copy }) {
  return (
    <footer className="desk-footer">
      <div className="desk-footer__inner">
        <p className="desk-footer__disclaimer">
          <Info size={15} aria-hidden="true" />
          <span>{copy.disclaimer}</span>
        </p>
        <p className="desk-footer__access">{copy.accessibilityNote}</p>
      </div>
    </footer>
  );
}
