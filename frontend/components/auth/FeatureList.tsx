"use client";

import {
  CheckCircle2,
  BrainCircuit,
  Rocket,
  ShieldCheck,
  FileCode2,
} from "lucide-react";

const features = [
  {
    icon: BrainCircuit,
    title: "Autonomous AI Agents",
  },
  {
    icon: FileCode2,
    title: "Full Stack Code Generation",
  },
  {
    icon: ShieldCheck,
    title: "AI Code Review",
  },
  {
    icon: Rocket,
    title: "Deployment Ready Projects",
  },
];

export default function FeatureList() {
  return (
    <div className="space-y-6">

      <h3 className="text-xl font-semibold">

        Platform Features

      </h3>

      <div className="space-y-5">

        {features.map((feature) => {

          const Icon = feature.icon;

          return (

            <div
              key={feature.title}
              className="flex items-center gap-4"
            >

              <div className="rounded-xl bg-indigo-500/10 p-3">

                <Icon
                  size={22}
                  className="text-indigo-500"
                />

              </div>

              <div>

                <div className="flex items-center gap-2">

                  <CheckCircle2
                    size={18}
                    className="text-green-500"
                  />

                  <span className="font-medium">

                    {feature.title}

                  </span>

                </div>

              </div>

            </div>

          );

        })}

      </div>

    </div>
  );
}