- VP-19 (contadores): Host arrastra G/R/S. PASS si durante el drag la consola Host no escupe committed … por-frame (0 commits/push porcelain) y el Cliente ve el overlay moverse en vivo.

```log
Host
02:58:31 CLIENT DEBUG    Registering DCC type Object
02:58:31 CLIENT DEBUG    Registering DCC type Mesh
02:58:31 CLIENT DEBUG    Registering DCC type Camera
02:58:31 CLIENT DEBUG    Registering DCC type Collection
02:58:31 CLIENT DEBUG    Registering DCC type SurfaceCurve
02:58:31 CLIENT DEBUG    Registering DCC type Curve
02:58:31 CLIENT DEBUG    Registering DCC type TextCurve
02:58:31 CLIENT DEBUG    Registering DCC type Image
02:58:31 CLIENT DEBUG    Registering DCC type SpotLight
02:58:31 CLIENT DEBUG    Registering DCC type PointLight
02:58:31 CLIENT DEBUG    Registering DCC type AreaLight
02:58:31 CLIENT DEBUG    Registering DCC type SunLight
02:58:31 CLIENT DEBUG    Registering DCC type Scene
02:58:31 CLIENT DEBUG    Registering DCC type Material
02:58:31 CLIENT DEBUG    Registering DCC type Armature
02:58:31 CLIENT DEBUG    Registering DCC type Action
02:58:31 CLIENT DEBUG    Registering DCC type World
02:58:31 CLIENT DEBUG    Registering DCC type MetaBall
02:58:31 CLIENT DEBUG    Registering DCC type Lattice
02:58:31 CLIENT DEBUG    Registering DCC type LightProbeSphere
02:58:31 CLIENT DEBUG    Registering DCC type LightProbePlane
02:58:31 CLIENT DEBUG    Registering DCC type LightProbeVolume
02:58:31 CLIENT DEBUG    Registering DCC type Speaker
02:58:31 CLIENT DEBUG    Registering DCC type VectorFont
02:58:31 CLIENT DEBUG    Registering DCC type Sound
02:58:31 CLIENT DEBUG    Registering DCC type WindowsPath
02:58:31 CLIENT DEBUG    Registering DCC type PosixPath
02:58:31 CLIENT DEBUG    Registering DCC type ShaderNodeTree
02:58:31 CLIENT DEBUG    Registering DCC type GeometryNodeTree
02:58:31 CLIENT DEBUG    Registering DCC type WoodTexture
02:58:31 CLIENT DEBUG    Registering DCC type VoronoiTexture
02:58:31 CLIENT DEBUG    Registering DCC type StucciTexture
02:58:31 CLIENT DEBUG    Registering DCC type NoiseTexture
02:58:31 CLIENT DEBUG    Registering DCC type MusgraveTexture
02:58:31 CLIENT DEBUG    Registering DCC type MarbleTexture
02:58:31 CLIENT DEBUG    Registering DCC type MagicTexture
02:58:31 CLIENT DEBUG    Registering DCC type ImageTexture
02:58:31 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
02:58:31 CLIENT DEBUG    Registering DCC type CloudsTexture
02:58:31 CLIENT DEBUG    Registering DCC type BlendTexture
02:58:31 CLIENT DEBUG    Registering DCC type ParticleSettings
02:58:31 CLIENT DEBUG    Registering DCC type Volume
02:58:31 CLIENT DEBUG    Registering DCC type GreasePencil
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Material("Material") at 0x000002077452B120> as 630b398f-28b1-41f9-8334-8599c90a78cf (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Mesh("Cube") at 0x000002077403C120> as cc5e31eb-048c-4b62-b307-042198f8777c (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed cc5e31eb-048c-4b62-b307-042198f8777c
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Object("Cube") at 0x000002077453AB20> as 89fcfbac-8521-4140-8a4a-1824b17fd9ed (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:31 CLIENT DEBUG    Registering <bpy_struct, PointLight("Light") at 0x000002077452BB20> as f544d5b7-8d8b-4700-b7a6-a29e26c15031 (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Object("Light") at 0x000002077453A420> as 9411ef0b-abcf-442b-8902-3c3f4de4a064 (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Camera("Camera") at 0x000002077403D620> as 54819f48-db15-4abf-baf5-dcc9bfd86084 (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Object("Camera") at 0x000002077453B220> as 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014 (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Collection("Collection") at 0x000002077452BDA0> as ede4ac5b-185a-44e9-bd5f-0027107b24aa (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:31 CLIENT DEBUG    Registering <bpy_struct, World("World") at 0x000002077452B8A0> as 91ff878d-75d0-4dcf-bdd9-694d717083b1 (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:31 CLIENT DEBUG    Registering <bpy_struct, Scene("Scene") at 0x00000207740500A0> as fb387565-7aa9-428c-9d8e-a095ee644c85 (owner:COMMON)
02:58:31 CLIENT DEBUG    Committed fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:31 CLIENT INFO     Adding remote origin (127.0.0.1:5555)
02:58:31 CLIENT INFO     Detecting realtime remote origin
02:58:31 CLIENT DEBUG    Register SessionListenTimer
02:58:31 CLIENT DEBUG    Register SessionStatusUpdate
02:58:31 CLIENT DEBUG    Register SessionUserSync
02:58:31 SERVER INFO     Listening on 5555.
Welcome the replication server shell.
   Type help or ? to list commands.

>> 02:58:31 SERVER DEBUG    Processing logging request from Host
02:58:31 SERVER INFO     Host logged in.
02:58:31 SERVER INFO     Host bound as authoritative host.
02:58:31 CLIENT INFO     Request server init
02:58:31 CLIENT DEBUG    found dependencies: []
02:58:31 CLIENT DEBUG    Committed 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:31 CLIENT DEBUG    Clearing 1 dependencies.
02:58:31 SERVER DEBUG    Committed 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:31 CLIENT DEBUG    found dependencies: [bpy.data.materials['Material']]
02:58:31 SERVER DEBUG    Receiving snapshot 1/10
02:58:31 CLIENT DEBUG    Committed cc5e31eb-048c-4b62-b307-042198f8777c
02:58:31 CLIENT DEBUG    Clearing 1 dependencies.
02:58:31 SERVER DEBUG    Committed cc5e31eb-048c-4b62-b307-042198f8777c
02:58:31 CLIENT DEBUG    found dependencies: [bpy.data.meshes['Cube']]
02:58:31 SERVER DEBUG    Receiving snapshot 2/10
02:58:31 CLIENT DEBUG    Committed 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:31 CLIENT DEBUG    found dependencies: []
02:58:31 SERVER DEBUG    Committed 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:31 SERVER DEBUG    Receiving snapshot 3/10
02:58:31 CLIENT DEBUG    Committed f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:31 CLIENT DEBUG    Clearing 1 dependencies.
02:58:31 SERVER DEBUG    Committed f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:31 CLIENT DEBUG    found dependencies: [bpy.data.lights['Light']]
02:58:31 SERVER DEBUG    Receiving snapshot 4/10
02:58:31 CLIENT DEBUG    Committed 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:31 CLIENT DEBUG    found dependencies: []
02:58:31 SERVER DEBUG    Committed 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:31 CLIENT DEBUG    Committed 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:31 SERVER DEBUG    Receiving snapshot 5/10
02:58:31 CLIENT DEBUG    Clearing 1 dependencies.
02:58:31 SERVER DEBUG    Committed 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:31 CLIENT DEBUG    found dependencies: [bpy.data.cameras['Camera']]
02:58:31 SERVER DEBUG    Receiving snapshot 6/10
02:58:31 CLIENT DEBUG    Committed 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:31 CLIENT DEBUG    Clearing 3 dependencies.
02:58:31 SERVER DEBUG    Committed 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:31 CLIENT DEBUG    found dependencies: [bpy.data.objects['Cube'], bpy.data.objects['Light'], bpy.data.objects['Camera']]
02:58:31 SERVER DEBUG    Receiving snapshot 7/10
02:58:31 CLIENT DEBUG    Committed ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:31 CLIENT DEBUG    found dependencies: []
02:58:31 SERVER DEBUG    Committed ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:31 SERVER DEBUG    Receiving snapshot 8/10
02:58:31 CLIENT DEBUG    Committed 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:31 CLIENT DEBUG    Clearing 2 dependencies.
02:58:31 SERVER DEBUG    Committed 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:31 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:58:31 SERVER DEBUG    Receiving snapshot 9/10
02:58:31 CLIENT DEBUG    Committed fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:31 SERVER DEBUG    Committed fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:31 SERVER DEBUG    Receiving snapshot 10/10
02:58:31 CLIENT INFO     Registering timers
02:58:31 CLIENT DEBUG    Register ClientUpdate
02:58:31 CLIENT DEBUG    Register DynamicRightSelectTimer
02:58:31 CLIENT DEBUG    Register ApplyTimer
02:58:31 CLIENT DEBUG    Timer SessionStatusUpdate already registered
02:58:31 CLIENT DEBUG    Timer SessionUserSync already registered
02:58:31 CLIENT DEBUG    Timer SessionListenTimer already registered
02:58:31 CLIENT DEBUG    Register LiveSyncTimer
02:58:31 CLIENT DEBUG    Flushing history
02:58:31 SERVER INFO     Done
02:58:31 CLIENT INFO     Live Sync: session endpoint 127.0.0.1:5556 (role=HOST broadcaster)
02:58:31 CLIENT INFO     Live Sync: broadcasting on port 5556
02:58:35 SERVER DEBUG    Processing logging request from Cliente
02:58:35 SERVER INFO     Cliente logged in.
02:58:35 SERVER INFO     Cliente - Snapshot : Pushing nodes catalog
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node cc5e31eb-048c-4b62-b307-042198f8777c
02:58:35 SERVER DEBUG    Cliente - Snapshot : pushing node 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:35 SERVER INFO     Cliente - Snapshot : done.
02:58:37 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:58:37 CLIENT DEBUG    Evaluate Scene
02:58:37 CLIENT DEBUG    Clearing 2 dependencies.
02:58:37 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:58:37 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:37 CLIENT DEBUG    Nothing to push
02:58:37 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (1 viewer(s) connected)
02:58:37 CLIENT DEBUG    Update selection
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:37 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:38 CLIENT DEBUG    Evaluate Cube
02:58:41 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:58:41 CLIENT DEBUG    Evaluate Scene
02:58:41 CLIENT DEBUG    Clearing 2 dependencies.
02:58:41 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:58:41 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:41 CLIENT DEBUG    Nothing to push
02:58:41 CLIENT DEBUG    Update selection
02:58:41 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=False)
```

```log
Cliente
02:58:35 CLIENT DEBUG    Registering DCC type Object
02:58:35 CLIENT DEBUG    Registering DCC type Mesh
02:58:35 CLIENT DEBUG    Registering DCC type Camera
02:58:35 CLIENT DEBUG    Registering DCC type Collection
02:58:35 CLIENT DEBUG    Registering DCC type SurfaceCurve
02:58:35 CLIENT DEBUG    Registering DCC type Curve
02:58:35 CLIENT DEBUG    Registering DCC type TextCurve
02:58:35 CLIENT DEBUG    Registering DCC type Image
02:58:35 CLIENT DEBUG    Registering DCC type SpotLight
02:58:35 CLIENT DEBUG    Registering DCC type PointLight
02:58:35 CLIENT DEBUG    Registering DCC type AreaLight
02:58:35 CLIENT DEBUG    Registering DCC type SunLight
02:58:35 CLIENT DEBUG    Registering DCC type Scene
02:58:35 CLIENT DEBUG    Registering DCC type Material
02:58:35 CLIENT DEBUG    Registering DCC type Armature
02:58:35 CLIENT DEBUG    Registering DCC type Action
02:58:35 CLIENT DEBUG    Registering DCC type World
02:58:35 CLIENT DEBUG    Registering DCC type MetaBall
02:58:35 CLIENT DEBUG    Registering DCC type Lattice
02:58:35 CLIENT DEBUG    Registering DCC type LightProbeSphere
02:58:35 CLIENT DEBUG    Registering DCC type LightProbePlane
02:58:35 CLIENT DEBUG    Registering DCC type LightProbeVolume
02:58:35 CLIENT DEBUG    Registering DCC type Speaker
02:58:35 CLIENT DEBUG    Registering DCC type VectorFont
02:58:35 CLIENT DEBUG    Registering DCC type Sound
02:58:35 CLIENT DEBUG    Registering DCC type WindowsPath
02:58:35 CLIENT DEBUG    Registering DCC type PosixPath
02:58:35 CLIENT DEBUG    Registering DCC type ShaderNodeTree
02:58:35 CLIENT DEBUG    Registering DCC type GeometryNodeTree
02:58:35 CLIENT DEBUG    Registering DCC type WoodTexture
02:58:35 CLIENT DEBUG    Registering DCC type VoronoiTexture
02:58:35 CLIENT DEBUG    Registering DCC type StucciTexture
02:58:35 CLIENT DEBUG    Registering DCC type NoiseTexture
02:58:35 CLIENT DEBUG    Registering DCC type MusgraveTexture
02:58:35 CLIENT DEBUG    Registering DCC type MarbleTexture
02:58:35 CLIENT DEBUG    Registering DCC type MagicTexture
02:58:35 CLIENT DEBUG    Registering DCC type ImageTexture
02:58:35 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
02:58:35 CLIENT DEBUG    Registering DCC type CloudsTexture
02:58:35 CLIENT DEBUG    Registering DCC type BlendTexture
02:58:35 CLIENT DEBUG    Registering DCC type ParticleSettings
02:58:35 CLIENT DEBUG    Registering DCC type Volume
02:58:35 CLIENT DEBUG    Registering DCC type GreasePencil
02:58:35 CLIENT INFO     Adding remote origin (localhost:5555)
02:58:35 CLIENT INFO     Detecting realtime remote origin
02:58:35 CLIENT DEBUG    Register SessionListenTimer
02:58:35 CLIENT DEBUG    Register SessionStatusUpdate
02:58:35 CLIENT DEBUG    Register SessionUserSync
02:58:35 CLIENT INFO     Snapshot: request init
02:58:35 CLIENT INFO     client init
02:58:35 CLIENT DEBUG    Snapshot : request node fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:35 CLIENT DEBUG    Committed fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:35 CLIENT DEBUG    Snapshot : request node 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:35 CLIENT DEBUG    Committed 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:35 CLIENT DEBUG    Snapshot : request node ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:35 CLIENT DEBUG    Committed ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:35 CLIENT DEBUG    Snapshot : request node 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:35 CLIENT DEBUG    Committed 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:35 CLIENT DEBUG    Snapshot : request node 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:35 CLIENT DEBUG    Committed 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:35 CLIENT DEBUG    Snapshot : request node 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:35 CLIENT DEBUG    Committed 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:35 CLIENT DEBUG    Snapshot : request node f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:35 CLIENT DEBUG    Committed f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:35 CLIENT DEBUG    Snapshot : request node 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:35 CLIENT DEBUG    Committed 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:35 CLIENT DEBUG    Snapshot : request node cc5e31eb-048c-4b62-b307-042198f8777c
02:58:35 CLIENT DEBUG    Committed cc5e31eb-048c-4b62-b307-042198f8777c
02:58:35 CLIENT DEBUG    Snapshot : request node 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:35 CLIENT DEBUG    Committed 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:35 CLIENT INFO     Snapshot : Applying 0 late updates.
02:58:35 CLIENT INFO     Snapshot : done.
02:58:35 CLIENT INFO     Intializing the scene
02:58:35 CLIENT INFO     Instantiating nodes
02:58:35 CLIENT INFO     Applying nodes
02:58:35 CLIENT DEBUG    Applying 630b398f-28b1-41f9-8334-8599c90a78cf
02:58:35 CLIENT DEBUG    Applying 54819f48-db15-4abf-baf5-dcc9bfd86084
02:58:35 CLIENT DEBUG    Applying f544d5b7-8d8b-4700-b7a6-a29e26c15031
02:58:35 CLIENT DEBUG    Applying cc5e31eb-048c-4b62-b307-042198f8777c
02:58:35 CLIENT DEBUG    Applying 3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014
02:58:35 CLIENT INFO     Live Sync: BlObject.load on 'Camera' (uuid '3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014', dump name 'Camera', dump uuid '3cb5f5ff-2f0d-4aeb-8379-5c88cbc3c014')
02:58:35 CLIENT DEBUG    Applying 9411ef0b-abcf-442b-8902-3c3f4de4a064
02:58:35 CLIENT INFO     Live Sync: BlObject.load on 'Light' (uuid '9411ef0b-abcf-442b-8902-3c3f4de4a064', dump name 'Light', dump uuid '9411ef0b-abcf-442b-8902-3c3f4de4a064')
02:58:35 CLIENT DEBUG    Applying 89fcfbac-8521-4140-8a4a-1824b17fd9ed
02:58:35 CLIENT INFO     Live Sync: BlObject.load on 'Cube' (uuid '89fcfbac-8521-4140-8a4a-1824b17fd9ed', dump name 'Cube', dump uuid '89fcfbac-8521-4140-8a4a-1824b17fd9ed')
02:58:35 CLIENT DEBUG    Applying 91ff878d-75d0-4dcf-bdd9-694d717083b1
02:58:35 CLIENT DEBUG    Applying ede4ac5b-185a-44e9-bd5f-0027107b24aa
02:58:35 CLIENT DEBUG    Flushing history
02:58:35 CLIENT DEBUG    Applying fb387565-7aa9-428c-9d8e-a095ee644c85
02:58:35 CLIENT DEBUG    Flushing history
02:58:35 CLIENT INFO     Registering timers
02:58:35 CLIENT DEBUG    Register ClientUpdate
02:58:35 CLIENT DEBUG    Register DynamicRightSelectTimer
02:58:35 CLIENT DEBUG    Register ApplyTimer
02:58:35 CLIENT DEBUG    Timer SessionStatusUpdate already registered
02:58:35 CLIENT DEBUG    Timer SessionUserSync already registered
02:58:35 CLIENT DEBUG    Timer SessionListenTimer already registered
02:58:35 CLIENT DEBUG    Register LiveSyncTimer
02:58:35 CLIENT DEBUG    Flushing history
02:58:35 CLIENT INFO     Live Sync: session endpoint localhost:5556 (role=VIEWER receiver)
02:58:35 CLIENT INFO     Live Sync: connected to localhost:5556
02:58:37 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:58:37 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:58:37 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:58:37 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:58:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:37 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:37 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:37 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:37 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:37 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:58:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:37 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:38 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:38 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:58:39 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:39 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:58:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:39 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:40 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:58:41 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:58:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
02:58:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:58:41 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
```

Observaciones: Tu decide si pasa o no.

- VP-20 A (cancel): arrastrar + Esc/clic derecho. PASS si el Cliente restaura el valor previo, sin keyframe huérfano.

```log
Host
02:38:20 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:38:20 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (1 viewer(s) connected)
02:38:22 CLIENT INFO     Live Sync: depsgraph batch Object:Cube
02:38:29 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:38:29 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=False)
02:38:31 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:38:31 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (1 viewer(s) connected)
02:38:31 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=True)
```

```log
Cliente
02:38:20 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:38:20 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:38:20 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:38:20 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:38:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:22 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:23 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:25 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:25 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:26 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:26 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:27 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:27 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:28 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:29 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:38:29 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:29 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:29 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:29 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:29 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:29 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:29 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [end=1, update=1]
02:38:31 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:38:31 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:38:31 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:38:31 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:38:31 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:31 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:31 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:31 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:38:31 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:38:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
```

Observaciones: `PASS`

- VP-20 B (confirmar): confirmar sin I → el overlay se limpia; luego I (Location, keyframe real) → llega por porcelain y se fija en el Cliente. PASS si limpia sin key y persiste con key real.

```log
Host
02:42:34 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:42:34 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (1 viewer(s) connected)
02:42:40 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:42:40 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=False)
02:42:41 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (1 viewer(s) connected)
02:42:43 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:42:49 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:42:49 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=True)
02:43:19 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:43:19 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 57 (1 viewer(s) connected)
02:43:20 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:43:20 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 57, cancelled=True)
02:43:21 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 57 (1 viewer(s) connected)
02:43:21 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:43:23 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:43:23 CLIENT INFO     Live Sync: Action 'Cube_acción' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: Action reference/slot changed on 'Cube' while streaming; publishing object + Action deps
02:43:24 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 57, cancelled=True)
02:43:29 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:43:29 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 57 (1 viewer(s) connected)
02:43:37 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:43:37 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 57, cancelled=True)
02:44:01 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:01 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 57 (1 viewer(s) connected)
02:44:06 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube, Scene:Scene
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:06 CLIENT INFO     Live Sync: Action reference/slot changed on 'Cube' while streaming; publishing object + Action deps
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:08 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:08 CLIENT INFO     Live Sync: committed Action 929026b0-b343-48f3-90ea-74c6583ff8fa (state 4 -> 1)
02:44:09 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 82, cancelled=True)
02:44:14 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:14 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 82 (1 viewer(s) connected)
02:44:16 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:16 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 82, cancelled=True)
02:44:18 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:18 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 82 (1 viewer(s) connected)
02:44:22 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Mesh:Cube, Object:Cube
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:22 CLIENT INFO     Live Sync: committed Action 929026b0-b343-48f3-90ea-74c6583ff8fa (state 4 -> 1)
02:44:23 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 130, cancelled=True)
02:44:30 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:30 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 130 (1 viewer(s) connected)
02:44:33 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:44:33 CLIENT INFO     Live Sync: committed Action 929026b0-b343-48f3-90ea-74c6583ff8fa (state 4 -> 1)
02:44:34 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 130, cancelled=True)
02:44:40 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 130 (1 viewer(s) connected)
02:44:40 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:42 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 35, cancelled=True)
02:44:42 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:58 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:44:58 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 35 (1 viewer(s) connected)
02:45:02 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:45:04 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Mesh:Cube, Object:Cube
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:04 CLIENT INFO     Live Sync: committed Action 929026b0-b343-48f3-90ea-74c6583ff8fa (state 4 -> 1)
02:45:05 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 35, cancelled=True)
02:45:09 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:45:09 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 85 (1 viewer(s) connected)
02:45:11 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube, Scene:Scene
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:12 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube, Scene:Scene
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:14 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Host' and not common
02:45:14 CLIENT INFO     Live Sync: committed Action 929026b0-b343-48f3-90ea-74c6583ff8fa (state 4 -> 1)
02:45:15 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 124, cancelled=True)
```

```log
Cliente
02:42:31 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:42:34 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:42:34 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:42:34 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:42:34 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:42:34 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:34 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:34 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:34 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:35 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:35 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:36 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:37 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:38 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:39 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:39 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:40 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:42:41 CLIENT INFO     Live Sync: depsgraph batch Collection:Collection, Collection:Scene Collection, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:42:41 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:42:41 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:42:41 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:42:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:41 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:42 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:43 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:43 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:44 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:44 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:45 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:45 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:46 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:46 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:47 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:47 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:48 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:48 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:49 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:42:49 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:42:49 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [end=1, update=1]
02:43:19 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:43:19 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 57)
02:43:19 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:43:19 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:19 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:43:20 CLIENT INFO     Live Sync: depsgraph batch Collection:Collection, Collection:Scene Collection, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:43:21 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:43:21 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 57)
02:43:21 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:43:21 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:43:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:43:23 CLIENT INFO     Live Sync: dropping 1 overlay(s) without restoring them: Action reloaded by the apply of 929026b0-b343-48f3-90ea-74c6583ff8fa
02:43:23 CLIENT WARNING  PublicationPolicy: blocked Delete from Client (viewers never publish the shared graph)
02:43:23 CLIENT INFO     Live Sync: BlObject.load on 'Cube' (uuid '892bdd37-e7d9-4ffa-b978-5880a3ea207b', dump name 'Cube', dump uuid '892bdd37-e7d9-4ffa-b978-5880a3ea207b')
02:43:23 CLIENT INFO     Live Sync: object update with no start for 'Cube'; rebuilt the overlay at frame 57
02:43:23 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 57)
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - marked as a remote echo
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:23 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:23 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:24 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [end=1, update=1]
02:43:24 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:29 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 57)
02:43:29 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:43:29 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:43:29 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:29 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:29 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:29 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:29 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:29 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:35 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:35 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:36 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:43:37 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:43:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:43:38 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 57)
02:44:01 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:44:01 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Camera, Object:Cube, Object:Light, Scene:Scene
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:06 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:06 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:07 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:07 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:08 CLIENT INFO     Live Sync: dropping 1 overlay(s) without restoring them: Action reloaded by the apply of 929026b0-b343-48f3-90ea-74c6583ff8fa
02:44:08 CLIENT INFO     Live Sync: object update with no start for 'Cube'; rebuilt the overlay at frame 82
02:44:08 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 82)
02:44:08 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:08 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - marked as a remote echo
02:44:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:44:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:14 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 82)
02:44:14 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:44:14 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:15 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:16 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:16 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:16 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:16 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:16 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:16 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:16 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:16 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:16 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:16 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:16 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:44:16 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:18 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 82)
02:44:18 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:44:18 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:18 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:18 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:18 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:18 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:18 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:18 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:18 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/3 message(s) [update=3]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:19 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:19 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:20 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:20 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:21 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:21 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT WARNING  Action 'Cube_acción' lost keyframes on reload: 21 -> 15 (payload carried 9 curve(s))
02:44:22 CLIENT INFO     Live Sync: dropping 1 overlay(s) without restoring them: Action reloaded by the apply of 929026b0-b343-48f3-90ea-74c6583ff8fa
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - marked as a remote echo
02:44:22 CLIENT INFO     Live Sync: object update with no start for 'Cube'; rebuilt the overlay at frame 130
02:44:22 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 130)
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:22 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:22 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:23 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:23 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [end=1, update=1]
02:44:23 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:30 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 130)
02:44:30 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:44:30 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:30 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:31 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:32 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT WARNING  Action 'Cube_acción' lost keyframes on reload: 21 -> 12 (payload carried 9 curve(s))
02:44:33 CLIENT INFO     Live Sync: dropping 1 overlay(s) without restoring them: Action reloaded by the apply of 929026b0-b343-48f3-90ea-74c6583ff8fa
02:44:33 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - marked as a remote echo
02:44:33 CLIENT INFO     Live Sync: object update with no start for 'Cube'; rebuilt the overlay at frame 130
02:44:33 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 130)
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:33 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:44:34 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:34 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:40 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 130)
02:44:40 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:44:40 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:40 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:41 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:41 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:42 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:42 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:42 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:42 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:44:42 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:58 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 35)
02:44:58 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:44:58 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:58 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:58 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:44:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:44:59 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:44:59 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:00 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:01 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:02 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:03 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:03 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:04 CLIENT WARNING  Action 'Cube_acción' received 0 curves but already holds 9; keeping the existing keyframes instead of wiping them
02:45:04 CLIENT INFO     Live Sync: dropping 1 overlay(s) without restoring them: Action reloaded by the apply of 929026b0-b343-48f3-90ea-74c6583ff8fa
02:45:04 CLIENT INFO     Live Sync: object update with no start for 'Cube'; rebuilt the overlay at frame 35
02:45:04 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 35)
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - marked as a remote echo
02:45:04 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:04 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:05 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:05 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [end=1, update=1]
02:45:05 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:09 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 85)
02:45:09 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
02:45:09 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:09 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:09 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:10 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:10 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:10 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:11 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:11 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:12 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:12 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:12 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:13 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:13 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT WARNING  Action 'Cube_acción' lost keyframes on reload: 30 -> 9 (payload carried 9 curve(s))
02:45:14 CLIENT INFO     Live Sync: dropping 1 overlay(s) without restoring them: Action reloaded by the apply of 929026b0-b343-48f3-90ea-74c6583ff8fa
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - marked as a remote echo
02:45:14 CLIENT INFO     Live Sync: object update with no start for 'Cube'; rebuilt the overlay at frame 124
02:45:14 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 124)
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:14 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:14 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:45:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
02:45:15 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:45:15 CLIENT INFO     Live Sync: depsgraph batch Action:Cube_acción, Object:Cube
02:45:15 CLIENT INFO     Live Sync: Action 929026b0-b343-48f3-90ea-74c6583ff8fa rejected - owner is 'COMMON', not 'Cliente' and not common
```

Observaciones: `PASS`

- VP-20 C (multi + deselect): selección múltiple, arrastrar, deseleccionar uno. PASS si se limpia ese objeto sin afectar al otro.

```log
Host
02:51:56 CLIENT DEBUG    Registering DCC type Object
02:51:56 CLIENT DEBUG    Registering DCC type Mesh
02:51:56 CLIENT DEBUG    Registering DCC type Camera
02:51:56 CLIENT DEBUG    Registering DCC type Collection
02:51:56 CLIENT DEBUG    Registering DCC type SurfaceCurve
02:51:56 CLIENT DEBUG    Registering DCC type Curve
02:51:56 CLIENT DEBUG    Registering DCC type TextCurve
02:51:56 CLIENT DEBUG    Registering DCC type Image
02:51:56 CLIENT DEBUG    Registering DCC type SpotLight
02:51:56 CLIENT DEBUG    Registering DCC type PointLight
02:51:56 CLIENT DEBUG    Registering DCC type AreaLight
02:51:56 CLIENT DEBUG    Registering DCC type SunLight
02:51:56 CLIENT DEBUG    Registering DCC type Scene
02:51:56 CLIENT DEBUG    Registering DCC type Material
02:51:56 CLIENT DEBUG    Registering DCC type Armature
02:51:56 CLIENT DEBUG    Registering DCC type Action
02:51:56 CLIENT DEBUG    Registering DCC type World
02:51:56 CLIENT DEBUG    Registering DCC type MetaBall
02:51:56 CLIENT DEBUG    Registering DCC type Lattice
02:51:56 CLIENT DEBUG    Registering DCC type LightProbeSphere
02:51:56 CLIENT DEBUG    Registering DCC type LightProbePlane
02:51:56 CLIENT DEBUG    Registering DCC type LightProbeVolume
02:51:56 CLIENT DEBUG    Registering DCC type Speaker
02:51:56 CLIENT DEBUG    Registering DCC type VectorFont
02:51:56 CLIENT DEBUG    Registering DCC type Sound
02:51:56 CLIENT DEBUG    Registering DCC type WindowsPath
02:51:56 CLIENT DEBUG    Registering DCC type PosixPath
02:51:56 CLIENT DEBUG    Registering DCC type ShaderNodeTree
02:51:56 CLIENT DEBUG    Registering DCC type GeometryNodeTree
02:51:56 CLIENT DEBUG    Registering DCC type WoodTexture
02:51:56 CLIENT DEBUG    Registering DCC type VoronoiTexture
02:51:56 CLIENT DEBUG    Registering DCC type StucciTexture
02:51:56 CLIENT DEBUG    Registering DCC type NoiseTexture
02:51:56 CLIENT DEBUG    Registering DCC type MusgraveTexture
02:51:56 CLIENT DEBUG    Registering DCC type MarbleTexture
02:51:56 CLIENT DEBUG    Registering DCC type MagicTexture
02:51:56 CLIENT DEBUG    Registering DCC type ImageTexture
02:51:56 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
02:51:56 CLIENT DEBUG    Registering DCC type CloudsTexture
02:51:56 CLIENT DEBUG    Registering DCC type BlendTexture
02:51:56 CLIENT DEBUG    Registering DCC type ParticleSettings
02:51:56 CLIENT DEBUG    Registering DCC type Volume
02:51:56 CLIENT DEBUG    Registering DCC type GreasePencil
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Material("Material") at 0x0000011FB9DEB120> as f87f371d-464c-4c4e-9f4c-6feb692062a9 (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Mesh("Cube") at 0x0000011FB982C120> as 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Object("Cube") at 0x0000011FB9DFAB20> as 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:56 CLIENT DEBUG    Registering <bpy_struct, PointLight("Light") at 0x0000011FB9DEBB20> as 490b2b14-63d4-4196-a50f-df7015b349f4 (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Object("Light") at 0x0000011FB9DFA420> as 0ae53163-e52b-44e4-9e6e-632aa47211be (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Camera("Camera") at 0x0000011FB982D620> as bda25257-08ac-4d2a-b842-a0d8d18c49a7 (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Object("Camera") at 0x0000011FB9DFB220> as d9789341-a737-418f-8961-11059e5e3649 (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed d9789341-a737-418f-8961-11059e5e3649
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Mesh("Cube.001") at 0x0000011FD9DD4108> as 7cd98568-0aec-44ca-8a6c-0936fcd94383 (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Object("Cube.001") at 0x0000011FD08F3208> as 4108406c-6db2-4c82-a14a-c3e37fcbcfec (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Mesh("Cube.002") at 0x0000011FD947C108> as e4f6f5c5-5602-4501-b143-a8a571f8bf0a (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Object("Cube.002") at 0x0000011FD9422B08> as 8852e217-cbbb-4e09-99b5-b665dbc93c9c (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Collection("Collection") at 0x0000011FB9DEBDA0> as 29033830-e381-427b-9809-5bf411c65965 (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 29033830-e381-427b-9809-5bf411c65965
02:51:56 CLIENT DEBUG    Registering <bpy_struct, World("World") at 0x0000011FB9DEB8A0> as 2b81a292-bcaa-48d2-a318-58e04499478a (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:56 CLIENT DEBUG    Registering <bpy_struct, Scene("Scene") at 0x0000011FB98400A0> as 2dae65c9-ec0b-4037-9692-f5df461d367d (owner:COMMON)
02:51:56 CLIENT DEBUG    Committed 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:56 CLIENT INFO     Adding remote origin (127.0.0.1:5555)
02:51:56 CLIENT INFO     Detecting realtime remote origin
02:51:56 CLIENT DEBUG    Register SessionListenTimer
02:51:56 CLIENT DEBUG    Register SessionStatusUpdate
02:51:56 CLIENT DEBUG    Register SessionUserSync
02:51:56 SERVER INFO     Listening on 5555.
Welcome the replication server shell.
   Type help or ? to list commands.

>> 02:51:57 SERVER DEBUG    Processing logging request from Host
02:51:57 SERVER INFO     Host logged in.
02:51:57 SERVER INFO     Host bound as authoritative host.
02:51:57 CLIENT INFO     Request server init
02:51:57 CLIENT DEBUG    found dependencies: []
02:51:57 CLIENT DEBUG    Committed f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.materials['Material']]
02:51:57 SERVER DEBUG    Receiving snapshot 1/14
02:51:57 CLIENT DEBUG    Committed 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.meshes['Cube']]
02:51:57 SERVER DEBUG    Receiving snapshot 2/14
02:51:57 CLIENT DEBUG    Committed 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:57 CLIENT DEBUG    found dependencies: []
02:51:57 SERVER DEBUG    Committed 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:57 CLIENT DEBUG    Committed 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:57 SERVER DEBUG    Receiving snapshot 3/14
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.lights['Light']]
02:51:57 SERVER DEBUG    Receiving snapshot 4/14
02:51:57 CLIENT DEBUG    Committed 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:57 CLIENT DEBUG    found dependencies: []
02:51:57 SERVER DEBUG    Committed 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:57 SERVER DEBUG    Receiving snapshot 5/14
02:51:57 CLIENT DEBUG    Committed bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.cameras['Camera']]
02:51:57 SERVER DEBUG    Receiving snapshot 6/14
02:51:57 CLIENT DEBUG    Committed d9789341-a737-418f-8961-11059e5e3649
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed d9789341-a737-418f-8961-11059e5e3649
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.materials['Material']]
02:51:57 SERVER DEBUG    Receiving snapshot 7/14
02:51:57 CLIENT DEBUG    Committed 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.meshes['Cube.001']]
02:51:57 SERVER DEBUG    Receiving snapshot 8/14
02:51:57 CLIENT DEBUG    Committed 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.materials['Material']]
02:51:57 SERVER DEBUG    Receiving snapshot 9/14
02:51:57 CLIENT DEBUG    Committed e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:57 CLIENT DEBUG    Clearing 1 dependencies.
02:51:57 SERVER DEBUG    Committed e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.meshes['Cube.002']]
02:51:57 SERVER DEBUG    Receiving snapshot 10/14
02:51:57 CLIENT DEBUG    Committed 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:57 CLIENT DEBUG    Clearing 5 dependencies.
02:51:57 SERVER DEBUG    Committed 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.objects['Cube'], bpy.data.objects['Light'], bpy.data.objects['Camera'], bpy.data.objects['Cube.001'], bpy.data.objects['Cube.002']]
02:51:57 SERVER DEBUG    Receiving snapshot 11/14
02:51:57 CLIENT DEBUG    Committed 29033830-e381-427b-9809-5bf411c65965
02:51:57 CLIENT DEBUG    found dependencies: []
02:51:57 SERVER DEBUG    Committed 29033830-e381-427b-9809-5bf411c65965
02:51:57 SERVER DEBUG    Receiving snapshot 12/14
02:51:57 CLIENT DEBUG    Committed 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:57 CLIENT DEBUG    Clearing 2 dependencies.
02:51:57 SERVER DEBUG    Committed 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:57 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:51:57 SERVER DEBUG    Receiving snapshot 13/14
02:51:57 CLIENT DEBUG    Committed 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:57 SERVER DEBUG    Committed 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:57 SERVER DEBUG    Receiving snapshot 14/14
02:51:57 CLIENT INFO     Registering timers
02:51:57 CLIENT DEBUG    Register ClientUpdate
02:51:57 CLIENT DEBUG    Register DynamicRightSelectTimer
02:51:57 SERVER INFO     Done
02:51:57 CLIENT DEBUG    Register ApplyTimer
02:51:57 CLIENT DEBUG    Timer SessionStatusUpdate already registered
02:51:57 CLIENT DEBUG    Timer SessionUserSync already registered
02:51:57 CLIENT DEBUG    Timer SessionListenTimer already registered
02:51:57 CLIENT DEBUG    Register LiveSyncTimer
02:51:57 CLIENT DEBUG    Flushing history
02:51:57 CLIENT DEBUG    Update selection
02:51:57 CLIENT INFO     Live Sync: session endpoint 127.0.0.1:5556 (role=HOST broadcaster)
02:51:57 CLIENT INFO     Live Sync: broadcasting on port 5556
02:51:57 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (0 viewer(s) connected)
02:51:59 SERVER DEBUG    Processing logging request from Cliente
02:51:59 SERVER INFO     Cliente logged in.
02:51:59 SERVER INFO     Cliente - Snapshot : Pushing nodes catalog
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 29033830-e381-427b-9809-5bf411c65965
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node d9789341-a737-418f-8961-11059e5e3649
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:59 SERVER DEBUG    Cliente - Snapshot : pushing node f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:59 SERVER INFO     Cliente - Snapshot : done.
02:52:02 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:02 CLIENT DEBUG    Evaluate Scene
02:52:02 CLIENT DEBUG    Clearing 2 dependencies.
02:52:02 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:02 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:02 CLIENT DEBUG    Nothing to push
02:52:02 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=True)
02:52:02 CLIENT DEBUG    Update selection
02:52:18 CLIENT INFO     Live Sync: object_transform start on 3 object(s) at frame 1 (1 viewer(s) connected)
02:52:18 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:18 CLIENT DEBUG    Evaluate Scene
02:52:18 CLIENT DEBUG    Clearing 2 dependencies.
02:52:18 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:18 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:18 CLIENT DEBUG    Nothing to push
02:52:18 CLIENT DEBUG    Update selection
02:52:20 CLIENT INFO     Live Sync: depsgraph batch Object:Cube, Object:Cube.001, Object:Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:20 CLIENT DEBUG    Evaluate Cube.002
02:52:20 CLIENT DEBUG    Evaluate Cube.001
02:52:20 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:21 CLIENT DEBUG    Evaluate Cube.002
02:52:21 CLIENT DEBUG    Evaluate Cube.001
02:52:21 CLIENT DEBUG    Evaluate Cube
02:52:22 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:22 CLIENT DEBUG    Evaluate Scene
02:52:22 CLIENT DEBUG    Clearing 2 dependencies.
02:52:22 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:22 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:22 CLIENT DEBUG    Nothing to push
02:52:22 CLIENT DEBUG    Update selection
02:52:23 CLIENT DEBUG    Evaluate Scene
02:52:23 CLIENT DEBUG    Clearing 2 dependencies.
02:52:23 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:23 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:23 CLIENT DEBUG    Nothing to push
02:52:23 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:23 CLIENT DEBUG    Evaluate Scene
02:52:23 CLIENT DEBUG    Clearing 2 dependencies.
02:52:23 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:23 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:23 CLIENT DEBUG    Nothing to push
02:52:23 CLIENT DEBUG    Update selection
02:52:24 CLIENT DEBUG    Evaluate Scene
02:52:24 CLIENT DEBUG    Clearing 2 dependencies.
02:52:24 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:24 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:24 CLIENT DEBUG    Nothing to push
02:52:24 CLIENT DEBUG    Update selection
02:52:24 CLIENT DEBUG    Evaluate Scene
02:52:24 CLIENT DEBUG    Clearing 2 dependencies.
02:52:24 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:24 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:24 CLIENT DEBUG    Nothing to push
02:52:24 CLIENT DEBUG    Update selection
02:52:25 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:25 CLIENT DEBUG    Evaluate Scene
02:52:25 CLIENT DEBUG    Clearing 2 dependencies.
02:52:25 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:25 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:25 CLIENT DEBUG    Nothing to push
02:52:25 CLIENT DEBUG    Update selection
02:52:26 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:26 CLIENT DEBUG    Evaluate Scene
02:52:26 CLIENT DEBUG    Clearing 2 dependencies.
02:52:26 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:26 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:26 CLIENT DEBUG    Nothing to push
02:52:26 CLIENT DEBUG    Evaluate Scene
02:52:26 CLIENT DEBUG    Clearing 2 dependencies.
02:52:26 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:26 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:26 CLIENT DEBUG    Nothing to push
02:52:26 CLIENT DEBUG    Update selection
02:52:28 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
02:52:28 CLIENT DEBUG    Evaluate Scene
02:52:28 CLIENT DEBUG    Clearing 2 dependencies.
02:52:28 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
02:52:28 CLIENT DEBUG    Nothing to commit on node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:52:28 CLIENT DEBUG    Nothing to push
02:52:28 CLIENT INFO     Live Sync: object_transform end (2 object(s) at frame 1, cancelled=True)
02:52:28 CLIENT DEBUG    Update selection
```

```log
Cliente
01:07.391  operator         | Server 'localhost' edited
02:51:59 CLIENT DEBUG    Registering DCC type Object
02:51:59 CLIENT DEBUG    Registering DCC type Mesh
02:51:59 CLIENT DEBUG    Registering DCC type Camera
02:51:59 CLIENT DEBUG    Registering DCC type Collection
02:51:59 CLIENT DEBUG    Registering DCC type SurfaceCurve
02:51:59 CLIENT DEBUG    Registering DCC type Curve
02:51:59 CLIENT DEBUG    Registering DCC type TextCurve
02:51:59 CLIENT DEBUG    Registering DCC type Image
02:51:59 CLIENT DEBUG    Registering DCC type SpotLight
02:51:59 CLIENT DEBUG    Registering DCC type PointLight
02:51:59 CLIENT DEBUG    Registering DCC type AreaLight
02:51:59 CLIENT DEBUG    Registering DCC type SunLight
02:51:59 CLIENT DEBUG    Registering DCC type Scene
02:51:59 CLIENT DEBUG    Registering DCC type Material
02:51:59 CLIENT DEBUG    Registering DCC type Armature
02:51:59 CLIENT DEBUG    Registering DCC type Action
02:51:59 CLIENT DEBUG    Registering DCC type World
02:51:59 CLIENT DEBUG    Registering DCC type MetaBall
02:51:59 CLIENT DEBUG    Registering DCC type Lattice
02:51:59 CLIENT DEBUG    Registering DCC type LightProbeSphere
02:51:59 CLIENT DEBUG    Registering DCC type LightProbePlane
02:51:59 CLIENT DEBUG    Registering DCC type LightProbeVolume
02:51:59 CLIENT DEBUG    Registering DCC type Speaker
02:51:59 CLIENT DEBUG    Registering DCC type VectorFont
02:51:59 CLIENT DEBUG    Registering DCC type Sound
02:51:59 CLIENT DEBUG    Registering DCC type WindowsPath
02:51:59 CLIENT DEBUG    Registering DCC type PosixPath
02:51:59 CLIENT DEBUG    Registering DCC type ShaderNodeTree
02:51:59 CLIENT DEBUG    Registering DCC type GeometryNodeTree
02:51:59 CLIENT DEBUG    Registering DCC type WoodTexture
02:51:59 CLIENT DEBUG    Registering DCC type VoronoiTexture
02:51:59 CLIENT DEBUG    Registering DCC type StucciTexture
02:51:59 CLIENT DEBUG    Registering DCC type NoiseTexture
02:51:59 CLIENT DEBUG    Registering DCC type MusgraveTexture
02:51:59 CLIENT DEBUG    Registering DCC type MarbleTexture
02:51:59 CLIENT DEBUG    Registering DCC type MagicTexture
02:51:59 CLIENT DEBUG    Registering DCC type ImageTexture
02:51:59 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
02:51:59 CLIENT DEBUG    Registering DCC type CloudsTexture
02:51:59 CLIENT DEBUG    Registering DCC type BlendTexture
02:51:59 CLIENT DEBUG    Registering DCC type ParticleSettings
02:51:59 CLIENT DEBUG    Registering DCC type Volume
02:51:59 CLIENT DEBUG    Registering DCC type GreasePencil
02:51:59 CLIENT INFO     Adding remote origin (localhost:5555)
02:51:59 CLIENT INFO     Detecting realtime remote origin
02:51:59 CLIENT DEBUG    Register SessionListenTimer
02:51:59 CLIENT DEBUG    Register SessionStatusUpdate
02:51:59 CLIENT DEBUG    Register SessionUserSync
02:51:59 CLIENT INFO     Snapshot: request init
02:51:59 CLIENT INFO     client init
02:51:59 CLIENT DEBUG    Snapshot : request node 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:59 CLIENT DEBUG    Committed 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:59 CLIENT DEBUG    Snapshot : request node 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:59 CLIENT DEBUG    Committed 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:59 CLIENT DEBUG    Snapshot : request node 29033830-e381-427b-9809-5bf411c65965
02:51:59 CLIENT DEBUG    Committed 29033830-e381-427b-9809-5bf411c65965
02:51:59 CLIENT DEBUG    Snapshot : request node 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:59 CLIENT DEBUG    Committed 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:59 CLIENT DEBUG    Snapshot : request node e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:59 CLIENT DEBUG    Committed e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:59 CLIENT DEBUG    Snapshot : request node 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:59 CLIENT DEBUG    Committed 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:59 CLIENT DEBUG    Snapshot : request node 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:59 CLIENT DEBUG    Committed 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:59 CLIENT DEBUG    Snapshot : request node d9789341-a737-418f-8961-11059e5e3649
02:51:59 CLIENT DEBUG    Committed d9789341-a737-418f-8961-11059e5e3649
02:51:59 CLIENT DEBUG    Snapshot : request node bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:59 CLIENT DEBUG    Committed bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:59 CLIENT DEBUG    Snapshot : request node 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:59 CLIENT DEBUG    Committed 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:59 CLIENT DEBUG    Snapshot : request node 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:59 CLIENT DEBUG    Committed 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:59 CLIENT DEBUG    Snapshot : request node 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:59 CLIENT DEBUG    Committed 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:59 CLIENT DEBUG    Snapshot : request node 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:59 CLIENT DEBUG    Committed 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:59 CLIENT DEBUG    Snapshot : request node f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:59 CLIENT DEBUG    Committed f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:59 CLIENT INFO     Snapshot : Applying 0 late updates.
02:51:59 CLIENT INFO     Snapshot : done.
02:51:59 CLIENT INFO     Intializing the scene
02:51:59 CLIENT INFO     Instantiating nodes
02:51:59 CLIENT INFO     Applying nodes
02:51:59 CLIENT DEBUG    Applying f87f371d-464c-4c4e-9f4c-6feb692062a9
02:51:59 CLIENT DEBUG    Applying e4f6f5c5-5602-4501-b143-a8a571f8bf0a
02:51:59 CLIENT DEBUG    Applying 7cd98568-0aec-44ca-8a6c-0936fcd94383
02:51:59 CLIENT DEBUG    Applying bda25257-08ac-4d2a-b842-a0d8d18c49a7
02:51:59 CLIENT DEBUG    Applying 490b2b14-63d4-4196-a50f-df7015b349f4
02:51:59 CLIENT DEBUG    Applying 3ad86bf1-ed6c-4e13-97a1-011d2aa0fbaa
02:51:59 CLIENT DEBUG    Applying 8852e217-cbbb-4e09-99b5-b665dbc93c9c
02:51:59 CLIENT INFO     Live Sync: BlObject.load on 'Cube.002' (uuid '8852e217-cbbb-4e09-99b5-b665dbc93c9c', dump name 'Cube.002', dump uuid '8852e217-cbbb-4e09-99b5-b665dbc93c9c')
02:51:59 CLIENT DEBUG    Applying 4108406c-6db2-4c82-a14a-c3e37fcbcfec
02:51:59 CLIENT INFO     Live Sync: BlObject.load on 'Cube.001' (uuid '4108406c-6db2-4c82-a14a-c3e37fcbcfec', dump name 'Cube.001', dump uuid '4108406c-6db2-4c82-a14a-c3e37fcbcfec')
02:51:59 CLIENT DEBUG    Applying d9789341-a737-418f-8961-11059e5e3649
02:51:59 CLIENT INFO     Live Sync: BlObject.load on 'Camera' (uuid 'd9789341-a737-418f-8961-11059e5e3649', dump name 'Camera', dump uuid 'd9789341-a737-418f-8961-11059e5e3649')
02:51:59 CLIENT DEBUG    Applying 0ae53163-e52b-44e4-9e6e-632aa47211be
02:51:59 CLIENT INFO     Live Sync: BlObject.load on 'Light' (uuid '0ae53163-e52b-44e4-9e6e-632aa47211be', dump name 'Light', dump uuid '0ae53163-e52b-44e4-9e6e-632aa47211be')
02:51:59 CLIENT DEBUG    Applying 83b2ad35-7221-4a6c-8e7f-a080c45f5f9c
02:51:59 CLIENT INFO     Live Sync: BlObject.load on 'Cube' (uuid '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', dump name 'Cube', dump uuid '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c')
02:51:59 CLIENT DEBUG    Applying 2b81a292-bcaa-48d2-a318-58e04499478a
02:51:59 CLIENT DEBUG    Applying 29033830-e381-427b-9809-5bf411c65965
02:51:59 CLIENT DEBUG    Flushing history
02:51:59 CLIENT DEBUG    Applying 2dae65c9-ec0b-4037-9692-f5df461d367d
02:51:59 CLIENT DEBUG    Flushing history
02:51:59 CLIENT INFO     Registering timers
02:51:59 CLIENT DEBUG    Register ClientUpdate
02:51:59 CLIENT DEBUG    Register DynamicRightSelectTimer
02:51:59 CLIENT DEBUG    Register ApplyTimer
02:51:59 CLIENT DEBUG    Timer SessionStatusUpdate already registered
02:51:59 CLIENT DEBUG    Timer SessionUserSync already registered
02:51:59 CLIENT DEBUG    Timer SessionListenTimer already registered
02:51:59 CLIENT DEBUG    Register LiveSyncTimer
02:51:59 CLIENT DEBUG    Flushing history
02:51:59 CLIENT INFO     Live Sync: session endpoint localhost:5556 (role=VIEWER receiver)
02:51:59 CLIENT INFO     Live Sync: connected to localhost:5556
02:51:59 CLIENT INFO     Live Sync: object update with no start for 'Cube.002'; rebuilt the overlay at frame 1
02:51:59 CLIENT INFO     Live Sync: 'Cube.002' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube.002' (D-60)
02:51:59 CLIENT INFO     Live Sync: keying object 'Cube.002' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:51:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:51:59 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube.002, Mesh:Cube.002, Object:Camera, Object:Cube, Object:Cube.001, Object:Cube.002, Object:Light, Scene:Scene
02:51:59 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:51:59 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:51:59 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:51:59 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:51:59 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:00 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:00 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube.002, Object:Cube.002
02:52:00 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:00 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT DEBUG    Update selection
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT DEBUG    Update selection
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT DEBUG    Update selection
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:01 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:01 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube.002, Object:Cube.002
02:52:01 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:01 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:02 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:02 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:02 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:02 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:02 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:02 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:02 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
02:52:02 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:18 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:52:18 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:18 CLIENT INFO     Live Sync: 'Cube.001' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube.001' (D-60)
02:52:18 CLIENT INFO     Live Sync: keying object 'Cube.001' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:18 CLIENT INFO     Live Sync: 'Cube.002' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube.002' (D-60)
02:52:18 CLIENT INFO     Live Sync: keying object 'Cube.002' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:18 CLIENT INFO     Live Sync: viewer applied 6/9 message(s) [start=3, update=6]
02:52:18 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Action:TL_obj_overlay_Cube.002, Mesh:Cube, Mesh:Cube.001, Mesh:Cube.002, Object:Camera, Object:Cube, Object:Cube.001, Object:Cube.002, Object:Light, Scene:Scene
02:52:18 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:18 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:18 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:18 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:19 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:19 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:19 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Action:TL_obj_overlay_Cube.002, Object:Cube, Object:Cube.001, Object:Cube.002
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/12 message(s) [update=12]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:20 CLIENT INFO     Live Sync: viewer applied 3/15 message(s) [update=15]
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:20 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:20 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/6 message(s) [update=6]
02:52:21 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Action:TL_obj_overlay_Cube.002, Object:Cube, Object:Cube.001, Object:Cube.002
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/12 message(s) [update=12]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/9 message(s) [update=9]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/6 message(s) [update=6]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:21 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:21 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:21 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:22 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Action:TL_obj_overlay_Cube.002, Object:Cube, Object:Cube.001, Object:Cube.002
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [end=2]
02:52:22 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:22 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:22 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:22 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Object:Cube
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: 'Cube.001' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube.001' (D-60)
02:52:23 CLIENT INFO     Live Sync: keying object 'Cube.001' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:23 CLIENT INFO     Live Sync: viewer applied 4/4 message(s) [end=1, start=1, update=2]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:23 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:23 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:23 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec']
02:52:24 CLIENT INFO     Live Sync: 'Cube.002' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube.002' (D-60)
02:52:24 CLIENT INFO     Live Sync: keying object 'Cube.002' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:24 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [end=1, start=1, update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube.002, Object:Cube.002
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:24 CLIENT INFO     Live Sync: 'Cube' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube' (D-60)
02:52:24 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:24 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [start=1, update=1]
02:52:24 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:24 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: 'Cube.001' has no usable Action/slot; created temporary Action 'TL_obj_overlay_Cube.001' (D-60)
02:52:25 CLIENT INFO     Live Sync: keying object 'Cube.001' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
02:52:25 CLIENT INFO     Live Sync: viewer applied 4/4 message(s) [start=1, update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Action:TL_obj_overlay_Cube.002, Object:Cube, Object:Cube.001, Object:Cube.002
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:25 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:25 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:25 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Action:TL_obj_overlay_Cube.002, Object:Cube, Object:Cube.001, Object:Cube.002
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [update=3]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.002' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 3/3 message(s) [end=1, update=2]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c', '8852e217-cbbb-4e09-99b5-b665dbc93c9c']
02:52:26 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:26 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:26 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Object:Cube, Object:Cube.001
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:27 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:27 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:27 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: depsgraph batch Action:TL_obj_overlay_Cube, Action:TL_obj_overlay_Cube.001, Object:Cube, Object:Cube.001
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 2/2 message(s) [update=2]
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube' rejected - no uuid stamped on it
02:52:28 CLIENT INFO     Live Sync: Action 'TL_obj_overlay_Cube.001' rejected - no uuid stamped on it
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
02:52:28 CLIENT INFO     Live Sync: viewer applied 4/4 message(s) [end=2, update=2]
02:52:28 CLIENT DEBUG    Ignoring distant update of ['4108406c-6db2-4c82-a14a-c3e37fcbcfec', '83b2ad35-7221-4a6c-8e7f-a080c45f5f9c']
```

Observaciones: `PASS`

- Sin Action / action*slot=None: objeto sin Action utilizable. PASS si aparece TL_obj_overlay*<obj> durante el drag y se elimina al terminar, sin escribir en slots[0].

```log
Host
 03:03:54 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
03:03:54 CLIENT DEBUG    Evaluate Scene
03:03:54 CLIENT DEBUG    Clearing 2 dependencies.
03:03:54 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
03:03:54 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
03:03:54 CLIENT DEBUG    Nothing to push
03:03:54 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 1 (1 viewer(s) connected)
03:03:54 CLIENT DEBUG    Update selection
03:03:56 CLIENT INFO     Live Sync: depsgraph batch Mesh:Cube, Object:Camera, Object:Cube, Object:Light, Scene:Scene
03:03:56 CLIENT DEBUG    Evaluate Camera
03:03:56 CLIENT DEBUG    Evaluate Light
03:03:56 CLIENT DEBUG    Evaluate Cube
03:03:56 CLIENT DEBUG    Clearing 1 dependencies.
03:03:56 CLIENT DEBUG    found dependencies: [bpy.data.materials['Material']]
03:03:56 CLIENT DEBUG    Nothing to commit on node cc5e31eb-048c-4b62-b307-042198f8777c
03:03:56 CLIENT DEBUG    Nothing to push
03:03:56 CLIENT DEBUG    Evaluate Cube
03:03:56 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:56 CLIENT DEBUG    Evaluate Scene
03:03:56 CLIENT DEBUG    Clearing 2 dependencies.
03:03:56 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
03:03:56 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
03:03:56 CLIENT DEBUG    Nothing to push
03:03:57 CLIENT DEBUG    Evaluate Scene
03:03:57 CLIENT DEBUG    Clearing 2 dependencies.
03:03:57 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
03:03:57 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
03:03:57 CLIENT DEBUG    Nothing to push
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT INFO     Live Sync: depsgraph batch Object:Cube
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:57 CLIENT DEBUG    Evaluate Cube
03:03:57 CLIENT DEBUG    Live Sync: skipping commit for object 'Cube' while streaming (Action/slot unchanged)
03:03:58 CLIENT DEBUG    Evaluate Scene
03:03:58 CLIENT DEBUG    Clearing 2 dependencies.
03:03:58 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
03:03:58 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
03:03:58 CLIENT DEBUG    Nothing to push
03:03:58 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
03:03:58 CLIENT DEBUG    Evaluate Scene
03:03:58 CLIENT DEBUG    Clearing 2 dependencies.
03:03:58 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
03:03:58 CLIENT DEBUG    Nothing to commit on node fb387565-7aa9-428c-9d8e-a095ee644c85
03:03:58 CLIENT DEBUG    Nothing to push
03:03:58 CLIENT DEBUG    Update selection
03:03:58 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 1, cancelled=False)
```

```log
Cliente
03:03:54 CLIENT INFO     Live Sync: keying object 'Cube' in XYZ mode -> rotation_euler (3 channel group(s) at frame 1)
03:03:54 CLIENT INFO     Live Sync: viewer applied 2/3 message(s) [start=1, update=2]
03:03:54 CLIENT INFO     Live Sync: depsgraph batch Action:TestAction, Object:Camera, Object:Cube, Object:Light, Scene:Scene
03:03:54 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:54 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:54 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:54 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:54 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:54 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:54 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:54 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:54 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:54 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:54 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:54 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:54 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:54 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: depsgraph batch Action:TestAction, Object:Cube
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:55 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:55 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:55 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: depsgraph batch Action:TestAction, Object:Cube
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:56 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:56 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:56 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:57 CLIENT INFO     Live Sync: depsgraph batch Action:TestAction, Object:Cube
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/5 message(s) [update=5]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/4 message(s) [update=4]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:57 CLIENT INFO     Live Sync: viewer applied 1/2 message(s) [update=2]
03:03:57 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:57 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: depsgraph batch Action:TestAction, Object:Cube
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
03:03:58 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [end=1]
03:03:58 CLIENT INFO     Live Sync: Action 712c6232-b488-4307-97c1-5b224b3b6171 rejected - owner is 'COMMON', not 'Cliente' and not common
03:03:58 CLIENT DEBUG    Ignoring distant update of ['89fcfbac-8521-4140-8a4a-1824b17fd9ed']
```

Observaciones: Utilice el codigo que tambien usaba con las armaduras, no se si sea correcto:

```python
import bpy
obj = bpy.context.active_object
ad = obj.animation_data or obj.animation_data_create()
act = ad.action or bpy.data.actions.new("TestAction")
ad.action = act
if bpy.app.version >= (5, 0, 0):
    if not len(act.slots):
        act.slots.new("OBJECT", obj.name)
    ad.action_slot = None   # condición KI-09
```
