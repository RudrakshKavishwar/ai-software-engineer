"use client";

import {
  createContext,
  useContext,
  useEffect,
  useState,
  ReactNode,
} from "react";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export interface User {
  id: string;
  name: string;
  email: string;
  avatar?: string;
}

interface AuthContextType {
  user: User | null;
  loading: boolean;
  isAuthenticated: boolean;

  login: (
    email: string,
    password: string
  ) => Promise<boolean>;

  register: (
    name: string,
    email: string,
    password: string
  ) => Promise<boolean>;

  logout: () => void;
}

const AuthContext =
  createContext<AuthContextType | null>(
    null
  );

export function AuthProvider({
  children,
}: {
  children: ReactNode;
}) {
  const [user, setUser] =
    useState<User | null>(null);

  const [loading, setLoading] =
    useState(true);

  useEffect(() => {
    restoreSession();
  }, []);

  async function restoreSession() {
    try {
      const stored =
        localStorage.getItem(
          "buildforge-user"
        );

      if (stored) {
        setUser(JSON.parse(stored));
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  async function login(
    email: string,
    password: string
  ) {
    try {
      // Backend integration later
      // const res = await fetch(`${API}/auth/login`)

      const loggedUser: User = {
        id: crypto.randomUUID(),
        name: email.split("@")[0],
        email,
      };

      setUser(loggedUser);

      localStorage.setItem(
        "buildforge-user",
        JSON.stringify(loggedUser)
      );

      return true;
    } catch (err) {
      console.error(err);
      return false;
    }
  }

  async function register(
    name: string,
    email: string,
    password: string
  ) {
    try {
      const registeredUser: User = {
        id: crypto.randomUUID(),
        name,
        email,
      };

      setUser(registeredUser);

      localStorage.setItem(
        "buildforge-user",
        JSON.stringify(registeredUser)
      );

      return true;
    } catch (err) {
      console.error(err);
      return false;
    }
  }

  function logout() {
    // Remove user session
    localStorage.removeItem(
      "buildforge-user"
    );

    // Future JWT support
    localStorage.removeItem(
      "access_token"
    );

    localStorage.removeItem(
      "refresh_token"
    );

    // Reset auth state
    setUser(null);
  }

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        isAuthenticated: !!user,
        login,
        register,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context =
    useContext(AuthContext);

  if (!context) {
    throw new Error(
      "useAuth must be used inside AuthProvider"
    );
  }

  return context;
}