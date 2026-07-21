"use client";

import {
  createContext,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from "react";

export type Theme =
  | "light"
  | "dark"
  | "system";

interface ThemeContextType {
  theme: Theme;
  resolvedTheme: "light" | "dark";
  setTheme: (theme: Theme) => void;
  toggleTheme: () => void;
}

const ThemeContext =
  createContext<ThemeContextType | null>(null);

export function ThemeProvider({
  children,
}: {
  children: ReactNode;
}) {

  const [theme, setThemeState] =
    useState<Theme>("system");

  const [resolvedTheme, setResolvedTheme] =
    useState<"light" | "dark">("dark");

  function applyTheme(
    next: Theme
  ) {

    const systemDark =
      window.matchMedia(
        "(prefers-color-scheme: dark)"
      ).matches;

    const resolved =
      next === "system"
        ? systemDark
          ? "dark"
          : "light"
        : next;

    setResolvedTheme(resolved);

    document.documentElement.classList.remove(
      "light",
      "dark"
    );

    document.documentElement.classList.add(
      resolved
    );

  }

  useEffect(() => {

    const saved =
      (localStorage.getItem(
        "theme"
      ) as Theme | null) ??
      "system";

    setThemeState(saved);

    applyTheme(saved);

    const media =
      window.matchMedia(
        "(prefers-color-scheme: dark)"
      );

    function update() {

      if (saved === "system") {

        applyTheme("system");

      }

    }

    media.addEventListener(
      "change",
      update
    );

    return () =>
      media.removeEventListener(
        "change",
        update
      );

  }, []);

  function setTheme(
    next: Theme
  ) {

    setThemeState(next);

    localStorage.setItem(
      "theme",
      next
    );

    applyTheme(next);

  }

  function toggleTheme() {

    setTheme(
      resolvedTheme === "dark"
        ? "light"
        : "dark"
    );

  }

  return (

    <ThemeContext.Provider
      value={{
        theme,
        resolvedTheme,
        setTheme,
        toggleTheme,
      }}
    >

      {children}

    </ThemeContext.Provider>

  );

}

export function useTheme() {

  const ctx =
    useContext(ThemeContext);

  if (!ctx) {

    throw new Error(
      "ThemeProvider missing"
    );

  }

  return ctx;

}