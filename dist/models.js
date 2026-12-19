// Generated with python sync-models.py
const version={
  "Veil": "c50096535b48cc23",
  "Before": "afc7663192973ee5",
  "Mira": "074506d40828b544",
  "Elara": "d4936298d2697aac",
  "Ishan": "dd07bc2ae1143d2a",
  "Sentinel": "b6d835c05de32ba7",
  "Aurelius": "b1b2d30f751421c0",
  "Regent": "19d92dcf04475046",
  "Hound": "bb8fcda7446b03f6",
  "Thread": "ec1eaf3dd25df526",
  "Key": "2b50abc68c1ca5e5",
  "Cuff": "bece621bd3c2dc59",
  "Signet": "304044f4fb7afb40",
  "Spear": "a0a000106dd0ea0e",
  "Blade": "4256aeb25f103d7e",
  "Heart": "786ce5a3adfbc3f3",
  "Rift": "1ea72651ed068946",
  "Kitchen": "2d385fd24580d707",
  "Bridge": "15d4a9816ee7c604",
  "Chamber": "28568c9e42ff2333",
  "Metro": "ca12a468f8c0e37a",
  "Vault": "1733d958441f1cc9",
  "Street": "92e3548913008bb8",
  "Bus": "00bd50477dc90b62"
}
export function modelURL(key){
 if(!Object.hasOwn(version,key))throw Error('Unregistered model '+key)
 return 'models/'+key+'.glb?v='+version[key]
}
