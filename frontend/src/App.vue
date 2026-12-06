<template>
  <header>
    <h1>OdontoSTL</h1>
    <nav>
      <RouterLink to="/">Estudios</RouterLink>
      <RouterLink to="/subir">Subir DICOM</RouterLink>
    </nav>
  </header>
  <main>
    <RouterView />
  </main>
</template>

<style>
body { margin: 0; font-family: system-ui, sans-serif; }
header { display: flex; align-items: center; gap: 2rem; padding: 0.75rem 1.5rem; border-bottom: 1px solid #ddd; }
header h1 { margin: 0; font-size: 1.25rem; }
nav { display: flex; gap: 1rem; }
main { padding: 1.5rem; }
</style>
