import "./globals.css";

export const metadata = { title: "RiskLens", description: "Nagpur civic & traffic intelligence platform" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
