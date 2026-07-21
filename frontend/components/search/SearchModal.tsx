"use client";

import {
  useEffect,
  useMemo,
  useState,
  useRef,
} from "react";

import { useRouter } from "next/navigation";

import {
  Search,
  FolderKanban,
  LayoutDashboard,
  Settings,
  Rocket,
  X,
} from "lucide-react";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface Project {
  name: string;
  files: number;
  file_list?: string[];
  path?: string;
  created_at?: string;
  status?: string;
}

interface Props {
  open: boolean;
  onClose: () => void;
}

function highlightText(
  text: string,
  query: string
) {

  if (!query) return text;

  const index =
    text
      .toLowerCase()
      .indexOf(
        query.toLowerCase()
      );

  if (index === -1) {

    return text;

  }

  return (

    <>

      {text.slice(0, index)}

      <span className="rounded bg-indigo-600 px-1 text-white">

        {text.slice(
          index,
          index + query.length
        )}

      </span>

      {text.slice(
        index + query.length
      )}

    </>

  );

}

export default function SearchModal({
  open,
  onClose,
}: Props) {

  const router = useRouter();

  const [query, setQuery] =
    useState("");

  const [projects, setProjects] =
    useState<Project[]>([]);

  const [loading, setLoading] =
    useState(false);

  const [selectedIndex, setSelectedIndex] =
    useState(0);
    
  const selectedRef =
    useRef<HTMLButtonElement>(null);

    useEffect(() => {

  selectedRef.current?.scrollIntoView({

    block: "nearest",

    behavior: "smooth",

  });

}, [selectedIndex]);

  const [recentSearches, setRecentSearches] =
    useState<string[]>([]);

  useEffect(() => {

    if (!open) return;

    loadProjects();

  }, [open]);

  useEffect(() => {

    if (!open) return;

    const saved =
      localStorage.getItem(
        "recent-searches"
      );

    if (saved) {

      setRecentSearches(
        JSON.parse(saved)
      );

    }

  }, [open]);

  async function loadProjects() {

    try {

      setLoading(true);

      const res = await fetch(
        `${API}/projects`
      );

      const data =
        await res.json();

      setProjects(
        data.projects ?? []
      );

    } catch (err) {

      console.error(err);

    } finally {

      setLoading(false);

    }

  }

  const navigation = [

    {
      name: "Dashboard",
      icon: LayoutDashboard,
      href: "/",
    },

    {
      name: "Generate Software",
      icon: Rocket,
      href: "/generate",
    },

    {
      name: "Projects",
      icon: FolderKanban,
      href: "/projects",
    },

    {
      name: "Settings",
      icon: Settings,
      href: "/settings",
    },

  ];

const filteredProjects =
  useMemo(() => {

    if (!query.trim()) {

      return projects;

    }

    const q =
      query.toLowerCase();

    return projects.filter((project) => {

      const projectName =
        project.name.toLowerCase();

      return (

        projectName.includes(q)

        ||

        projectName
          .replace(/[-_\s]/g, "")
          .includes(
            q.replace(/[-_\s]/g, "")
          )

      );

    });

  }, [projects, query]);

  const filteredFiles =
  useMemo(() => {

    if (!query.trim()) {

      return [];

    }

    const q =
      query.toLowerCase();

    return projects.flatMap((project) =>

      (project.file_list ?? [])

        .filter((file) => {

          const name =
            file.toLowerCase();

          return (

            name.includes(q)

            ||

            name
              .replace(/\//g, "")
              .includes(
                q.replace(/\//g, "")
              )

          );

        })

        .map((file) => ({

          project: project.name,

          file,

        }))

    );

  }, [projects, query]);

  const filteredPages =
    navigation.filter((item) =>
      item.name
        .toLowerCase()
        .includes(
          query.toLowerCase()
        )
    );

  const results = [

    ...filteredPages.map(
      (item) => ({
        type: "page",
        ...item,
      })
    ),

    ...filteredProjects.map(
      (item) => ({
        type: "project",
        ...item,
      })
    ),

  ];

  useEffect(() => {

    function handleKey(
      e: KeyboardEvent
    ) {

      if (e.key === "Escape") {

        onClose();

        return;

      }

      if (
        e.key === "ArrowDown"
      ) {

        e.preventDefault();

        setSelectedIndex((i) =>
          Math.min(
            i + 1,
            results.length - 1
          )
        );

      }

      if (
        e.key === "ArrowUp"
      ) {

        e.preventDefault();

        setSelectedIndex((i) =>
          Math.max(i - 1, 0)
        );

      }

      if (
        e.key === "Enter"
      ) {

        const item =
          results[selectedIndex];

        if (!item) return;

        if (
          item.type === "page"
        ) {

          router.push((item as any).href as string);

        } else {

          router.push(
            `/projects/${encodeURIComponent(item.name)}`
          );

        }

        saveRecent(
          item.name
        );

        onClose();

      }

    }

    window.addEventListener(
      "keydown",
      handleKey
    );

    return () =>
      window.removeEventListener(
        "keydown",
        handleKey
      );

  }, [
    results,
    selectedIndex,
  ]);

  function saveRecent(
    value: string
  ) {

    const items = [

      value,

      ...recentSearches.filter(
        (x) => x !== value
      ),

    ].slice(0, 5);

    setRecentSearches(
      items
    );

    localStorage.setItem(
      "recent-searches",
      JSON.stringify(items)
    );

  }

  if (!open) return null;

  return (

<div className="fixed inset-0 z-[100] flex items-start justify-center bg-black/60 backdrop-blur-sm">

<div className="mt-24 w-full max-w-2xl overflow-hidden rounded-3xl border border-zinc-800 bg-[#09090b] shadow-2xl">

<div className="flex items-center gap-3 border-b border-zinc-800 px-6 py-5">

<Search
size={20}
className="text-zinc-500"
/>

<input
autoFocus
value={query}
onChange={(e)=>
setQuery(
e.target.value
)
}
placeholder="Search projects or pages..."
className="flex-1 bg-transparent outline-none placeholder:text-zinc-500"
/>

<button
onClick={onClose}
className="rounded-lg p-2 hover:bg-zinc-800"
>

<X size={18}/>

</button>

</div>

<div className="max-h-[500px] overflow-y-auto">

{loading && (

<div className="p-10 text-center text-zinc-500">

Loading Projects...

</div>

)}

{filteredPages.length>0 && (

<div>

<div className="px-6 pt-5 pb-2 text-xs uppercase tracking-wider text-zinc-500">

Pages

</div>

{filteredPages.map((item)=>{

const Icon=item.icon;

return(

<button
key={item.href}
onClick={()=>{
router.push(item.href);
saveRecent(item.name);
onClose();
}}
className="flex w-full items-center gap-4 px-6 py-4 transition hover:bg-zinc-900"
>

<Icon
size={18}
className="text-indigo-400"
/>

<div className="text-left">

<div>

{item.name}

</div>

<div className="text-xs text-zinc-500">

Navigation

</div>

</div>

</button>

);

})}

</div>

)}

{filteredProjects.length>0 && (

<div>

<div className="px-6 pt-6 pb-2 text-xs uppercase tracking-wider text-zinc-500">

Projects

</div>

{filteredProjects.map((project, index)=>(

<button
key={project.name}
onClick={()=>{
router.push(
`/projects/${encodeURIComponent(project.name)}`
);
saveRecent(project.name);
onClose();
}}
className={`flex w-full items-center gap-4 px-6 py-4 transition ${
selectedIndex ===
filteredPages.length +
index
? "bg-indigo-600/20"
: "hover:bg-zinc-900"
}`}
>

<FolderKanban
size={18}
className="text-green-400"
/>

<div className="text-left">

<div>

{highlightText(
  project.name,
  query
)}

</div>

<div className="text-xs text-zinc-500">

{project.files} Files

</div>

</div>

</button>

))}

</div>

)}

{filteredFiles.length > 0 && (

<div>

<div className="px-6 pt-6 pb-2 text-xs uppercase tracking-wider text-zinc-500">

Files

</div>

{filteredFiles.map((item) => (

<button
  key={`${item.project}-${item.file}`}
  onClick={() => {

    router.push(
      `/projects/${encodeURIComponent(item.project)}`
    );

    onClose();

  }}
  className="flex w-full items-center gap-4 px-6 py-4 transition hover:bg-zinc-900"
>

<div className="rounded bg-indigo-500/20 px-2 py-1 text-xs">

FILE

</div>

<div>

<div>

{highlightText(
  item.file,
  query
)}

</div>

<div className="text-xs text-zinc-500">

{item.project}

</div>

</div>

</button>

))}

</div>

)}

{filteredPages.length===0 &&
filteredProjects.length===0 &&
!loading && (

<div className="flex flex-col items-center justify-center px-10 py-12 text-center">

  <Search
    size={42}
    className="mb-5 text-zinc-700"
  />

  <h3 className="text-lg font-semibold text-white">

    No results found

  </h3>

  <p className="mt-2 max-w-sm text-sm text-zinc-500">

    We couldn't find any matching pages, projects, or files.

  </p>

  <div className="mt-6 rounded-2xl border border-zinc-800 bg-zinc-900 p-5">

    <p className="mb-3 text-xs font-semibold uppercase tracking-wider text-zinc-500">

      Try searching for

    </p>

    <div className="flex flex-wrap justify-center gap-2">

      {[
        "Hospital",
        "Snake",
        "README.md",
        "main.py",
        "settings.py",
      ].map((item) => (

        <button
          key={item}
          onClick={() => setQuery(item)}
          className="rounded-xl border border-zinc-700 bg-zinc-950 px-3 py-2 text-sm transition hover:border-indigo-500 hover:text-white"
        >

          {item}

        </button>

      ))}

    </div>

  </div>

</div>

)}

</div>

</div>

</div>

  );

}