"use client";

import { ReactNode } from "react";
import { Toaster } from "sonner";

import { ThemeProvider, useTheme } from "@/context/ThemeContext";
import { GenerationProvider } from "@/context/GenerationContext";
import { AuthProvider } from "@/context/AuthContext";

function Providers({
  children,
}: {
  children: ReactNode;
}) {
  const { theme } = useTheme();

  return (
    <AuthProvider>

      <GenerationProvider>

        {children}

        <Toaster
          richColors
          closeButton
          position="top-right"
          theme={theme}
        />

      </GenerationProvider>

    </AuthProvider>
  );
}

export default function AppProviders({
  children,
}: {
  children: ReactNode;
}) {
  return (
    <ThemeProvider>

      <Providers>

        {children}

      </Providers>

    </ThemeProvider>
  );
}