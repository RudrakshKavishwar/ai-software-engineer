"use client";

import { ReactNode } from "react";

import Logo from "./Logo";
import AuthBackground from "./AuthBackground";
import FeatureList from "./FeatureList";

interface Props {
  title: string;
  subtitle: string;
  children: ReactNode;
}

export default function AuthLayout({
  title,
  subtitle,
  children,
}: Props) {
  return (
    <div className="relative flex min-h-screen overflow-hidden bg-white text-zinc-900 dark:bg-[#09090b] dark:text-white">

      <AuthBackground />

      {/* Left */}

      <div className="relative hidden w-1/2 flex-col justify-between border-r border-zinc-200 p-14 dark:border-zinc-800 lg:flex">

        <div>

          <Logo />

          <div className="mt-20">

            <h1 className="max-w-xl text-6xl font-black leading-tight">

              Autonomous

              <br />

              AI Software

              <br />

              Engineer

            </h1>

            <p className="mt-8 max-w-lg text-lg text-zinc-600 dark:text-zinc-400">

              Build production-ready software with autonomous AI agents,
              automated code review, documentation, validation, and deployment.

            </p>

          </div>

        </div>

        <FeatureList />

      </div>

      {/* Right */}

      <div className="relative flex flex-1 items-center justify-center p-8">

        <div className="w-full max-w-md">

          <div className="mb-10">

            <h2 className="text-4xl font-bold">

              {title}

            </h2>

            <p className="mt-3 text-zinc-600 dark:text-zinc-400">

              {subtitle}

            </p>

          </div>

          {children}

        </div>

      </div>

    </div>
  );
}