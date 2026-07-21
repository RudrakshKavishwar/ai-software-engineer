"use client";

import {
  useEffect,
} from "react";

import {
  useRouter,
} from "next/navigation";

import AuthLayout from "@/components/auth/AuthLayout";
import RegisterForm from "@/components/auth/RegisterForm";

import { useAuth } from "@/context/AuthContext";

export default function RegisterPage() {
  const router = useRouter();

  const {
    loading,
    isAuthenticated,
  } = useAuth();

  useEffect(() => {
    if (
      !loading &&
      isAuthenticated
    ) {
      router.replace("/");
    }
  }, [
    loading,
    isAuthenticated,
    router,
  ]);

  if (loading) {
    return null;
  }

  return (
    <AuthLayout
      title="Create Account"
      subtitle="Start building software with AI."
    >

      <RegisterForm />

    </AuthLayout>
  );
}