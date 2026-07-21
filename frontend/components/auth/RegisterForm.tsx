"use client";

import { useState } from "react";

import Link from "next/link";
import { useRouter } from "next/navigation";

import {
  Loader2,
  Mail,
  User,
} from "lucide-react";

import { useAuth } from "@/context/AuthContext";

import PasswordInput from "./PasswordInput";
import SocialLogin from "./SocialLogin";

export default function RegisterForm() {
  const router = useRouter();

  const { register } = useAuth();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] =
    useState("");

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");

  async function handleSubmit(
    e: React.FormEvent
  ) {
    e.preventDefault();

    setError("");

    if (!name.trim()) {
      setError("Name is required.");
      return;
    }

    if (!email.trim()) {
      setError("Email is required.");
      return;
    }

    if (!password.trim()) {
      setError("Password is required.");
      return;
    }

    setLoading(true);

    const success =
      await register(
        name,
        email,
        password
      );

    setLoading(false);

    if (!success) {
      setError(
        "Registration failed."
      );
      return;
    }

    router.push("/");
  }

  return (
    <div className="space-y-8">

      <form
        onSubmit={handleSubmit}
        className="space-y-5"
      >

        <div className="relative">

          <User
            size={18}
            className="absolute left-4 top-1/2 -translate-y-1/2 text-zinc-400"
          />

          <input
            placeholder="Full Name"
            value={name}
            onChange={(e) =>
              setName(
                e.target.value
              )
            }
            className="w-full rounded-xl border border-zinc-300 bg-white py-3 pl-12 pr-4 dark:border-zinc-700 dark:bg-zinc-900"
          />

        </div>

        <div className="relative">

          <Mail
            size={18}
            className="absolute left-4 top-1/2 -translate-y-1/2 text-zinc-400"
          />

          <input
            type="email"
            placeholder="Email Address"
            value={email}
            onChange={(e) =>
              setEmail(
                e.target.value
              )
            }
            className="w-full rounded-xl border border-zinc-300 bg-white py-3 pl-12 pr-4 dark:border-zinc-700 dark:bg-zinc-900"
          />

        </div>

        <PasswordInput
          value={password}
          onChange={setPassword}
        />

        {error && (

          <div className="rounded-xl bg-red-500/10 p-3 text-red-500">

            {error}

          </div>

        )}

        <button
          disabled={loading}
          className="flex w-full items-center justify-center rounded-xl bg-indigo-600 py-3 font-semibold text-white hover:bg-indigo-500"
        >

          {loading ? (

            <>

              <Loader2
                size={18}
                className="mr-2 animate-spin"
              />

              Creating Account...

            </>

          ) : (

            "Create Account"

          )}

        </button>

      </form>

      <SocialLogin />

      <div className="text-center text-sm">

        Already have an account?{" "}

        <Link
          href="/login"
          className="font-semibold text-indigo-500"
        >

          Sign In

        </Link>

      </div>

    </div>
  );
}