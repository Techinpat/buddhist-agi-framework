import './globals.css';

export const metadata = {
  title: 'Buddhist AGI Demo',
  description: 'A cognitive architecture for aligned AGI, inspired by Paṭiccasamuppāda',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
