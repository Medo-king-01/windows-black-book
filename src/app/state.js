import { store } from '../services/storage.js';

export const state = {
  read: new Set(store.get('read', [])),
  typedRead: new Set(store.get('typedRead', [])),
  fav: new Set(store.get('fav', [])),
  favSections: new Set(store.get('favSections', [])),
  positions: store.get('positions', {}),
  checks: store.get('checks', {}),
  font: store.get('font', 16),
  openGroups: new Set(store.get('groups', ['start'])),
};

export function saveState() {
  store.set('read', [...state.read]);
  store.set('typedRead', [...state.typedRead]);
  store.set('fav', [...state.fav]);
  store.set('favSections', [...state.favSections]);
  store.set('positions', state.positions);
  store.set('checks', state.checks);
  store.set('groups', [...state.openGroups]);
}
