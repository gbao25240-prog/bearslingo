const paths = {
  dashboard:'M3 10l9-7 9 7v11h-6v-7H9v7H3Z',
  curricula:'M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14',
  study:'M3 8h15v13H3zM7 4h14v13M7 13h7m-7 4h4',
  review:'M3 12a9 9 0 103-6.7L3 8m0-5v5h5',
  skills:'M3 15v-3a9 9 0 0118 0v3M3 13h4v7H5q-2 0-2-2Zm18 0h-4v7h2q2 0 2-2Z',
  placement:'M5 4h14v17H5zM9 3h6v4H9zM9 14l2 2 4-5',
  recommendations:'M9 18c0-4-4-4-4-9a7 7 0 0114 0c0 5-4 5-4 9ZM10 21h4',
  'ai-tutor':'M10 3q1 8 8 9-7 1-8 9-1-8-8-9 7-1 8-9ZM19 2v6m-3-3h6',
  analytics:'M4 20V9m8 11V4m8 16v-6',
  gamification:'M6 3h12v6a6 6 0 01-12 0ZM6 5H2q0 7 5 7M18 5h4q0 7-5 7M12 15v6m-4 0h8',
  notifications:'M4 17h16l-2-4V9a6 6 0 00-12 0v4ZM10 20q2 3 4 0',
  profile:'M16 7a4 4 0 11-8 0 4 4 0 118 0ZM4 21a8 7 0 0116 0',
  admin:'M12 2l9 4v6q0 6-9 10-9-4-9-10V6ZM8 12l3 3 5-6',
  moon:'M20 15A9 9 0 019 3a9 9 0 1011 12Z',
  sun:'M16 12a4 4 0 11-8 0 4 4 0 118 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
  logout:'M10 3H4v18h6m-1-9h12m-5-5 5 5-5 5',
  menu:'M3 6h18M3 12h18M3 18h18', close:'M5 5l14 14M5 19 19 5',
}
export function Icon({name}:{name:keyof typeof paths}) {
  return <svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d={paths[name]}/></svg>
}
