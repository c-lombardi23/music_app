<template>
  <div>
    <h1>New Albums</h1>
    <ul>
      <li v-for="album in new_albums" :key="album.id">
        <b>{{ album.artist }}</b> - {{ album.title }}
        ({{ album.genre }}, {{ album.release_date }})
      </li>
    </ul>
  </div>
</template>

<script>
export default {
  data() {
    return {
      new_albums: []
    }
  },
  mounted() {
    fetch('http://127.0.0.1:8000/new_albums')
      .then(res => res.json())
      .then(data => this.new_albums = data.new_albums || [])
      .catch(err => console.error(err));
  }
}
</script>

<style>
body { font-family: sans-serif; margin: 2rem; }
li { margin-bottom: 0.5rem; }
</style>
