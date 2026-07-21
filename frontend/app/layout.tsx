import type { Metadata } from "next";
import { Inter } from "next/font/google";

import "./globals.css";

import AppProviders from "@/components/providers/AppProviders";

const inter = Inter({
  subsets: ["latin"],
  display: "swap",
});

export const metadata: Metadata = {
  title: "BuildForge AI",
  description:
    "Autonomous AI Software Engineer",
  applicationName:
    "BuildForge AI",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {

  return (

    <html
      lang="en"
      suppressHydrationWarning
    >

      <body
        className={`${inter.className} antialiased`}
      >

        <AppProviders>

          {children}

        </AppProviders>

      </body>

    </html>

  );

}