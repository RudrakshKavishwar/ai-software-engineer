"use client";

export default function AuthBackground() {
  return (
    <>
      <div className="absolute -left-40 top-0 h-[500px] w-[500px] rounded-full bg-indigo-500/15 blur-3xl" />

      <div className="absolute bottom-0 right-0 h-[450px] w-[450px] rounded-full bg-violet-500/10 blur-3xl" />

      <div className="absolute left-1/3 top-1/2 h-[300px] w-[300px] rounded-full bg-cyan-500/10 blur-3xl" />
    </>
  );
}