export function VaaradhiLogo({ size = 42 }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 48 48"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden="true"
    >
      <rect width="48" height="48" rx="12" fill="#0F2942" />
      {/* Stylized bridge arch ("Vaaradhi") connecting two pillars */}
      <path
        d="M8 31C11.5 21 17.5 16 24 16C30.5 16 36.5 21 40 31"
        stroke="#F59E0B"
        strokeWidth="3.5"
        strokeLinecap="round"
      />
      <path
        d="M12 31C15 24.5 19.2 21.5 24 21.5C28.8 21.5 33 24.5 36 31"
        stroke="#FEF3C7"
        strokeWidth="2.2"
        strokeLinecap="round"
      />
      <path
        d="M8 34.5H40"
        stroke="#FFFFFF"
        strokeWidth="2.5"
        strokeLinecap="round"
      />
      <circle cx="24" cy="12" r="2.2" fill="#F59E0B" />
    </svg>
  );
}
