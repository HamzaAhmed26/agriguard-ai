import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'AgriGuard AI',
  description: 'AI-Powered Low-Pesticide Platform for UK Farmers',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-[#0A0F0A] text-white">{children}</body>
    </html>
  );
}