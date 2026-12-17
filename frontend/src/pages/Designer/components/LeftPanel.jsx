import { useState } from 'react';
import { Search, X as XIcon, LayoutTemplate } from 'lucide-react';
import useDesignStore from '../store/designStore';

const PLANT_ITEMS = [
  { kind: 'tree', name: 'Tree', icon: '🌳', size: 1.1 },
  { kind: 'palm', name: 'Palm Tree', icon: '🌴', size: 1.0 },
  { kind: 'shrub', name: 'Shrub', icon: '🌿', size: 0.8 },
  { kind: 'rose', name: 'Rose Bush', icon: '🌹', size: 0.7 },
  { kind: 'flower', name: 'Flowers', icon: '🌸', size: 0.55 },
  { kind: 'grass', name: 'Grass Patch', icon: '🌱', size: 1.25 },
];

const OBJECT_ITEMS = [
  { kind: 'pathway', name: 'Pathway', icon: '🟫', size: 0.55 },
  { kind: 'pond', name: 'Pond', icon: '💧', size: 1.1 },
  { kind: 'fountain', name: 'Fountain', icon: '⛲', size: 0.8 },
  { kind: 'bench', name: 'Garden Bench', icon: '🪑', size: 0.7 },
  { kind: 'light', name: 'Garden Light', icon: '💡', size: 0.45 },
  { kind: 'fence', name: 'Fence', icon: '🟧', size: 0.55 },
  { kind: 'patio', name: 'Patio Area', icon: '⬜', size: 1.25 },
  { kind: 'shed', name: 'Garden Shed', icon: '🏚️', size: 1.0 },
  { kind: 'compost', name: 'Compost Bin', icon: '♻️', size: 0.65 },
  { kind: 'gazebo', name: 'Gazebo', icon: '⛺', size: 1.1 },
  { kind: 'pool', name: 'Swimming Pool', icon: '🏊', size: 1.25 },
  { kind: 'pergola', name: 'Pergola', icon: '🏗️', size: 1.1 },
  { kind: 'birdbath', name: 'Bird Bath', icon: '🐦', size: 0.65 },
  { kind: 'firepit', name: 'Fire Pit', icon: '🔥', size: 0.75 },
  { kind: 'veggie', name: 'Veggie Patch', icon: '🥦', size: 0.9 },
];

const SURFACE_ITEMS = [
  { kind: 'bed', name: 'Garden Bed', icon: '🟫' },
  { kind: 'path', name: 'Path', icon: '🚶' },
  { kind: 'paving', name: 'Paving', icon: '⬜' },
  { kind: 'gravel', name: 'Gravel', icon: '🪨' },
  { kind: 'water', name: 'Water Feature', icon: '💧' },
];

const TABS = ['Plants', 'Surfaces', 'Objects', 'Templates'];

export default function LeftPanel({ dimensions }) {
  const [tab, setTab] = useState('Plants');
  const [search, setSearch] = useState('');
  const addItem = useDesignStore((s) => s.addItem);
  const drawKind = useDesignStore((s) => s.drawKind);
  const setDrawKind = useDesignStore((s) => s.setDrawKind);

  const placeAtRandom = (item, type) => {
    const margin = 0.5;
    const w = Math.max(1, dimensions?.width || 10);
    const h = Math.max(1, dimensions?.height || 10);
    addItem({
      type, kind: item.kind, name: item.name, icon: item.icon, size: item.size,
      x: +(margin + Math.random() * Math.max(0.1, w - margin * 2)).toFixed(2),
      y: +(margin + Math.random() * Math.max(0.1, h - margin * 2)).toFixed(2),
    });
  };

  const handleDragStart = (e, item, placeType) => {
    e.dataTransfer.effectAllowed = 'copy';
    e.dataTransfer.setData('application/json', JSON.stringify({ ...item, placeType }));
  };

  if (tab === 'Surfaces') {
    return (
      <div className="w-52 bg-gray-900 border-r border-gray-800 flex flex-col flex-shrink-0">
        <Tabs tab={tab} setTab={setTab} />
        <div className="flex-1 overflow-y-auto p-2 space-y-1">
          <p className="px-2 py-1.5 text-xs text-gray-500">Click a surface, then drag on the lawn to draw it.</p>
          {SURFACE_ITEMS.map((item) => (
            <button
              key={item.kind}
              onClick={() => setDrawKind(drawKind === item.kind ? null : item.kind)}
              className={`w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-left transition-all ${
                drawKind === item.kind ? 'bg-green-700/40 border border-green-500' : 'bg-gray-800/60 hover:bg-gray-700 border border-transparent'
              }`}
            >
              <span className="text-lg w-6 text-center leading-none flex-shrink-0">{item.icon}</span>
              <span className="text-gray-200 text-xs font-medium truncate">{item.name}</span>
            </button>
          ))}
        </div>
      </div>
    );
  }

  const list = tab === 'Plants' ? PLANT_ITEMS : tab === 'Objects' ? OBJECT_ITEMS : null;
  const filtered = list && search
    ? list.filter((i) => i.name.toLowerCase().includes(search.toLowerCase()))
    : list;

  return (
    <div className="w-52 bg-gray-900 border-r border-gray-800 flex flex-col flex-shrink-0">
      <Tabs tab={tab} setTab={setTab} />

      {list ? (
        <>
          <div className="p-2 border-b border-gray-800 flex-shrink-0">
            <div className="relative">
              <Search size={12} className="absolute left-2.5 top-1/2 -translate-y-1/2 text-gray-500 pointer-events-none" />
              <input
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder={`Search ${tab.toLowerCase()}…`}
                className="w-full bg-gray-800 border border-gray-700 rounded-lg pl-7 pr-7 py-1.5 text-xs text-gray-200 placeholder-gray-600 focus:outline-none focus:border-green-500"
              />
              {search && (
                <button onClick={() => setSearch('')} className="absolute right-2 top-1/2 -translate-y-1/2 text-gray-500 hover:text-gray-300" aria-label="Clear search">
                  <XIcon size={11} />
                </button>
              )}
            </div>
          </div>
          <div className="flex-1 overflow-y-auto p-2 space-y-1">
            {filtered.length === 0 ? (
              <p className="text-xs text-gray-600 text-center py-4">No items match</p>
            ) : (
              filtered.map((item) => {
                const placeType = tab === 'Plants' ? 'plant' : 'object';
                return (
                  <button
                    key={item.kind}
                    draggable
                    onDragStart={(e) => handleDragStart(e, item, placeType)}
                    onClick={() => placeAtRandom(item, placeType)}
                    className="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl bg-gray-800/60 hover:bg-gray-700 text-left transition-all hover:-translate-y-px group cursor-grab active:cursor-grabbing"
                  >
                    <span className="text-lg w-6 text-center leading-none flex-shrink-0">{item.icon}</span>
                    <span className="text-gray-200 text-xs font-medium group-hover:text-white truncate">{item.name}</span>
                  </button>
                );
              })
            )}
          </div>
          <div className="px-3 py-2 border-t border-gray-800 text-center flex-shrink-0">
            <p className="text-xs text-gray-600">Drag onto the lawn, or click to place</p>
          </div>
        </>
      ) : (
        <div className="flex-1 flex flex-col items-center justify-center p-6 text-center gap-2">
          <LayoutTemplate size={22} className="text-gray-700" />
          <p className="text-xs text-gray-600">Starter layouts arrive in a later step.</p>
        </div>
      )}
    </div>
  );
}

function Tabs({ tab, setTab }) {
  return (
    <div className="flex border-b border-gray-800 flex-shrink-0">
      {TABS.map((t) => (
        <button
          key={t}
          onClick={() => setTab(t)}
          className={`flex-1 text-xs font-semibold py-2.5 transition-colors ${
            tab === t ? 'text-white border-b-2 border-green-500' : 'text-gray-500 hover:text-gray-300'
          }`}
        >
          {t}
        </button>
      ))}
    </div>
  );
}
