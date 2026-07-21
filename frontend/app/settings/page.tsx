"use client";

import { useEffect, useState } from "react";

import AppShell from "@/components/ui/AppShell";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface Settings {
    theme:
      | "light"
      | "dark"
      | "system";
  provider: string;
  model: string;
  temperature: number;
  max_tokens: number;
  auto_review: boolean;
  auto_validation: boolean;
  auto_documentation: boolean;
  auto_run: boolean;
}

export default function SettingsPage() {
  const [settings, setSettings] =
    useState<Settings | null>(null);

  const [saving, setSaving] =
    useState(false);

  useEffect(() => {
    loadSettings();
  }, []);

  async function loadSettings() {
    try {
      const res = await fetch(
        `${API}/settings`
      );

      const data = await res.json();

      setSettings(data);
    } catch (err) {
      console.error(err);
    }
  }

  async function saveSettings() {
    if (!settings) return;

    setSaving(true);

    try {
      await fetch(`${API}/settings`, {
        method: "PUT",
        headers: {
          "Content-Type":
            "application/json",
        },
        body: JSON.stringify(settings),
      });
    } catch (err) {
      console.error(err);
    } finally {
      setSaving(false);
    }
  }

  if (!settings) {
    return (
      <AppShell>
        <div className="flex h-full items-center justify-center text-zinc-400">
          Loading settings...
        </div>
      </AppShell>
    );
  }

  return (
    <AppShell>
      <div className="min-h-full bg-white p-10 text-zinc-900 transition-colors duration-300 dark:bg-[#09090b] dark:text-white">

        <div className="mb-10">

          <h1 className="text-5xl font-bold">

            Settings

          </h1>

          <p className="mt-3 text-zinc-400">

            Configure BuildForge AI.

          </p>

        </div>

        <div className="grid gap-6 lg:grid-cols-2">

          <SettingCard title="Theme">

            <select
              value={settings.theme}
              onChange={(e) =>
                setSettings({
                  ...settings,
                  theme: e.target.value as "light" | "dark" | "system",
                })
              }
              className="w-full rounded-xl border border-zinc-700 bg-white dark:bg-zinc-900 p-3"
            >
              <option value="dark">
                Dark
              </option>

              <option value="light">
                Light
              </option>

              <option value="system">
                System
              </option>

            </select>

          </SettingCard>

          <SettingCard title="AI Provider">

            <select
              value={settings.provider}
              onChange={(e) =>
                setSettings({
                  ...settings,
                  provider:
                    e.target.value,
                })
              }
              className="w-full rounded-xl border border-zinc-700 bg-white dark:bg-zinc-900 p-3"
            >
              <option>
                Gemini
              </option>

              <option>
                OpenAI
              </option>

              <option>
                Claude
              </option>

              <option>
                Ollama
              </option>

            </select>

          </SettingCard>

          <SettingCard title="Model">

            <input
              value={settings.model}
              onChange={(e) =>
                setSettings({
                  ...settings,
                  model:
                    e.target.value,
                })
              }
              className="w-full rounded-xl border border-zinc-700 bg-white dark:bg-zinc-900 p-3"
            />

          </SettingCard>

          <SettingCard title="Temperature">

            <input
              type="number"
              step="0.1"
              value={
                settings.temperature
              }
              onChange={(e) =>
                setSettings({
                  ...settings,
                  temperature:
                    Number(
                      e.target.value
                    ),
                })
              }
              className="w-full rounded-xl border border-zinc-700 bg-white dark:bg-zinc-900 p-3"
            />

          </SettingCard>

          <SettingCard title="Max Tokens">

            <input
              type="number"
              value={
                settings.max_tokens
              }
              onChange={(e) =>
                setSettings({
                  ...settings,
                  max_tokens:
                    Number(
                      e.target.value
                    ),
                })
              }
              className="w-full rounded-xl border border-zinc-700 bg-white dark:bg-zinc-900 p-3"
            />

          </SettingCard>

        </div>

        <div className="mt-8 flex flex-wrap gap-6">

          <Toggle
            label="Auto Review"
            checked={
              settings.auto_review
            }
            onChange={(v) =>
              setSettings({
                ...settings,
                auto_review: v,
              })
            }
          />

          <Toggle
            label="Auto Validation"
            checked={
              settings.auto_validation
            }
            onChange={(v) =>
              setSettings({
                ...settings,
                auto_validation: v,
              })
            }
          />

          <Toggle
            label="Auto Documentation"
            checked={
              settings.auto_documentation
            }
            onChange={(v) =>
              setSettings({
                ...settings,
                auto_documentation: v,
              })
            }
          />

          <Toggle
            label="Auto Run"
            checked={
              settings.auto_run
            }
            onChange={(v) =>
              setSettings({
                ...settings,
                auto_run: v,
              })
            }
          />

        </div>

        <button
          onClick={saveSettings}
          disabled={saving}
          className="mt-10 rounded-xl bg-indigo-600 px-8 py-4 font-semibold transition hover:bg-indigo-500 disabled:opacity-50"
        >

          {saving
            ? "Saving..."
            : "Save Settings"}

        </button>

      </div>
    </AppShell>
  );
}

function SettingCard({
  title,
  children,
}: {
  title: string;
  children: React.ReactNode;
}) {
  return (
    <div className="rounded-3xl border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-900 p-6">

      <h2 className="mb-4 text-lg font-semibold">

        {title}

      </h2>

      {children}

    </div>
  );
}

function Toggle({
  label,
  checked,
  onChange,
}: {
  label: string;
  checked: boolean;
  onChange: (
    value: boolean
  ) => void;
}) {
  return (
    <label className="flex items-center gap-3">

      <input
        type="checkbox"
        checked={checked}
        onChange={(e) =>
          onChange(
            e.target.checked
          )
        }
      />

      <span>

        {label}

      </span>

    </label>
  );
}