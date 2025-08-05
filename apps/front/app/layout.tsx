import type { Metadata } from "next";
import { Analytics } from "@vercel/analytics/next";
import "./globals.css";
import suit from "@/utils/fonts";

export const metadata: Metadata = {
  title: process.env.PROJECT_NAME,
  description: process.env.PROJECT_DESCRIPTION,
  other: {
    canonical: "https://latpeed.com",
  },
  openGraph: {
    title: process.env.PROJECT_NAME,
    description: process.env.PROJECT_DESCRIPTION,
    images: [
      {
        url: "/OpenGraph.jpg",
        width: 1200,
        height: 630,
        alt: process.env.PROJECT_NAME,
      },
    ],
    siteName: process.env.PROJECT_NAME,
    type: "website",
    locale: "ko_KR",
    url: "https://latpeed.com",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="ko" className={`${suit.className} dark`}>
      <body>
        {children}
        <Analytics />
      </body>
    </html>
  );
}
