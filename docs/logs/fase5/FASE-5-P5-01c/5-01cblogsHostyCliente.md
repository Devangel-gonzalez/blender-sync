Despues de asignar un valor a los campos de las constrains, se dejan de transmitir (o al cliente le dejan de llegar, aunque yo creo que se dejan de transmitir porque como es por porcelain, se nota que se transmiten por ahi porque en el host se alenta al ser por porcelain, despues de asigna valor, en el host ya no se alenta porque ya no pasa por porcelain, es mi suposicion no la verdad absolutam hace falta datos reales y tu investigacion).

Host

```log
00:06.203  blend            | Read blend: "C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\Constrains.blend"
21:35:22 CLIENT DEBUG    Registering DCC type Object
21:35:22 CLIENT DEBUG    Registering DCC type Mesh
21:35:22 CLIENT DEBUG    Registering DCC type Camera
21:35:22 CLIENT DEBUG    Registering DCC type Collection
21:35:22 CLIENT DEBUG    Registering DCC type SurfaceCurve
21:35:22 CLIENT DEBUG    Registering DCC type Curve
21:35:22 CLIENT DEBUG    Registering DCC type TextCurve
21:35:22 CLIENT DEBUG    Registering DCC type Image
21:35:22 CLIENT DEBUG    Registering DCC type SpotLight
21:35:22 CLIENT DEBUG    Registering DCC type PointLight
21:35:22 CLIENT DEBUG    Registering DCC type AreaLight
21:35:22 CLIENT DEBUG    Registering DCC type SunLight
21:35:22 CLIENT DEBUG    Registering DCC type Scene
21:35:22 CLIENT DEBUG    Registering DCC type Material
21:35:22 CLIENT DEBUG    Registering DCC type Armature
21:35:22 CLIENT DEBUG    Registering DCC type Action
21:35:22 CLIENT DEBUG    Registering DCC type World
21:35:22 CLIENT DEBUG    Registering DCC type MetaBall
21:35:22 CLIENT DEBUG    Registering DCC type Lattice
21:35:22 CLIENT DEBUG    Registering DCC type LightProbeSphere
21:35:22 CLIENT DEBUG    Registering DCC type LightProbePlane
21:35:22 CLIENT DEBUG    Registering DCC type LightProbeVolume
21:35:22 CLIENT DEBUG    Registering DCC type Speaker
21:35:22 CLIENT DEBUG    Registering DCC type VectorFont
21:35:22 CLIENT DEBUG    Registering DCC type Sound
21:35:22 CLIENT DEBUG    Registering DCC type WindowsPath
21:35:22 CLIENT DEBUG    Registering DCC type PosixPath
21:35:22 CLIENT DEBUG    Registering DCC type ShaderNodeTree
21:35:22 CLIENT DEBUG    Registering DCC type GeometryNodeTree
21:35:22 CLIENT DEBUG    Registering DCC type WoodTexture
21:35:22 CLIENT DEBUG    Registering DCC type VoronoiTexture
21:35:22 CLIENT DEBUG    Registering DCC type StucciTexture
21:35:22 CLIENT DEBUG    Registering DCC type NoiseTexture
21:35:22 CLIENT DEBUG    Registering DCC type MusgraveTexture
21:35:22 CLIENT DEBUG    Registering DCC type MarbleTexture
21:35:22 CLIENT DEBUG    Registering DCC type MagicTexture
21:35:22 CLIENT DEBUG    Registering DCC type ImageTexture
21:35:22 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
21:35:22 CLIENT DEBUG    Registering DCC type CloudsTexture
21:35:22 CLIENT DEBUG    Registering DCC type BlendTexture
21:35:22 CLIENT DEBUG    Registering DCC type ParticleSettings
21:35:22 CLIENT DEBUG    Registering DCC type Volume
21:35:22 CLIENT DEBUG    Registering DCC type GreasePencil
21:35:22 CLIENT DEBUG    Registering <bpy_struct, Armature("Esqueleto") at 0x000002006A7929A0> as b47ec442-9ccc-4a78-ac97-d2edb290c4c2 (owner:Host)
21:35:22 CLIENT DEBUG    Committed b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:22 CLIENT DEBUG    Registering <bpy_struct, Object("Esqueleto") at 0x000002006A6E9620> as 783e8ddd-46e0-4843-a57f-92c572d6f579 (owner:Host)
21:35:22 CLIENT DEBUG    Committed 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:22 CLIENT DEBUG    Registering <bpy_struct, Camera("Cámara") at 0x000002004632B588> as 4d841b7e-d9a6-4d91-a974-b097dc6d18b2 (owner:Host)
21:35:22 CLIENT DEBUG    Committed 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:22 CLIENT DEBUG    Registering <bpy_struct, Object("Cámara") at 0x0000020063F83908> as 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e (owner:Host)
21:35:22 CLIENT DEBUG    Committed 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:22 CLIENT DEBUG    Registering <bpy_struct, Collection("Collection") at 0x000002006A792C20> as b9c74899-13ee-4705-b185-3c46075f8fe7 (owner:Host)
21:35:22 CLIENT DEBUG    Committed b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:22 CLIENT DEBUG    Registering <bpy_struct, World("World") at 0x000002006A7924A0> as 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef (owner:Host)
21:35:22 CLIENT DEBUG    Committed 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:22 CLIENT DEBUG    Registering <bpy_struct, Scene("Scene") at 0x000002006A7F2060> as fb179a93-729c-4bd9-9f77-c6479f7e9349 (owner:Host)
21:35:22 CLIENT DEBUG    Committed fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:22 CLIENT INFO     Adding remote origin (127.0.0.1:5555)
21:35:22 CLIENT INFO     Detecting realtime remote origin
21:35:22 CLIENT DEBUG    Register SessionListenTimer
21:35:22 CLIENT DEBUG    Register SessionStatusUpdate
21:35:22 CLIENT DEBUG    Register SessionUserSync
21:35:23 SERVER INFO     Listening on 5555.
Welcome the replication server shell.
   Type help or ? to list commands.

>> 21:35:23 SERVER DEBUG    Processing logging request from Host
21:35:23 SERVER INFO     Host logged in.
21:35:23 SERVER INFO     Host bound as authoritative host.
21:35:23 CLIENT INFO     Request server init
21:35:23 CLIENT DEBUG    found dependencies: []
21:35:23 CLIENT DEBUG    Registering DCC type Object
21:35:23 CLIENT DEBUG    Registering DCC type Mesh
21:35:23 CLIENT DEBUG    Registering DCC type Camera
21:35:23 CLIENT DEBUG    Registering DCC type Collection
21:35:23 CLIENT DEBUG    Registering DCC type SurfaceCurve
21:35:23 CLIENT DEBUG    Registering DCC type Curve
21:35:23 CLIENT DEBUG    Registering DCC type TextCurve
21:35:23 CLIENT DEBUG    Registering DCC type Image
21:35:23 CLIENT DEBUG    Registering DCC type SpotLight
21:35:23 CLIENT DEBUG    Registering DCC type PointLight
21:35:23 CLIENT DEBUG    Registering DCC type AreaLight
21:35:23 CLIENT DEBUG    Registering DCC type SunLight
21:35:23 CLIENT DEBUG    Registering DCC type Scene
21:35:23 CLIENT DEBUG    Registering DCC type Material
21:35:23 CLIENT DEBUG    Registering DCC type Armature
21:35:23 CLIENT DEBUG    Registering DCC type Action
21:35:23 CLIENT DEBUG    Registering DCC type World
21:35:23 CLIENT DEBUG    Registering DCC type MetaBall
21:35:23 CLIENT DEBUG    Registering DCC type Lattice
21:35:23 CLIENT DEBUG    Registering DCC type LightProbeSphere
21:35:23 CLIENT DEBUG    Registering DCC type LightProbePlane
21:35:23 CLIENT DEBUG    Registering DCC type LightProbeVolume
21:35:23 CLIENT DEBUG    Registering DCC type Speaker
21:35:23 CLIENT DEBUG    Registering DCC type VectorFont
21:35:23 CLIENT DEBUG    Registering DCC type Sound
21:35:23 CLIENT DEBUG    Registering DCC type WindowsPath
21:35:23 CLIENT DEBUG    Registering DCC type PosixPath
21:35:23 CLIENT DEBUG    Registering DCC type ShaderNodeTree
21:35:23 CLIENT DEBUG    Registering DCC type GeometryNodeTree
21:35:23 CLIENT DEBUG    Registering DCC type WoodTexture
21:35:23 CLIENT DEBUG    Registering DCC type VoronoiTexture
21:35:23 CLIENT DEBUG    Registering DCC type StucciTexture
21:35:23 CLIENT DEBUG    Registering DCC type NoiseTexture
21:35:23 CLIENT DEBUG    Registering DCC type MusgraveTexture
21:35:23 CLIENT DEBUG    Registering DCC type MarbleTexture
21:35:23 CLIENT DEBUG    Registering DCC type MagicTexture
21:35:23 CLIENT DEBUG    Registering DCC type ImageTexture
21:35:23 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
21:35:23 CLIENT DEBUG    Registering DCC type CloudsTexture
21:35:23 CLIENT DEBUG    Registering DCC type BlendTexture
21:35:23 CLIENT DEBUG    Registering DCC type ParticleSettings
21:35:23 CLIENT DEBUG    Registering DCC type Volume
21:35:23 CLIENT DEBUG    Registering DCC type GreasePencil
21:35:23 CLIENT DEBUG    Registering DCC type Object
21:35:23 CLIENT DEBUG    Registering DCC type Mesh
21:35:23 CLIENT DEBUG    Registering DCC type Camera
21:35:23 CLIENT DEBUG    Registering DCC type Collection
21:35:23 CLIENT DEBUG    Registering DCC type SurfaceCurve
21:35:23 CLIENT DEBUG    Registering DCC type Curve
21:35:23 CLIENT DEBUG    Registering DCC type TextCurve
21:35:23 CLIENT DEBUG    Registering DCC type Image
21:35:23 CLIENT DEBUG    Registering DCC type SpotLight
21:35:23 CLIENT DEBUG    Registering DCC type PointLight
21:35:23 CLIENT DEBUG    Registering DCC type AreaLight
21:35:23 CLIENT DEBUG    Registering DCC type SunLight
21:35:23 CLIENT DEBUG    Registering DCC type Scene
21:35:23 CLIENT DEBUG    Registering DCC type Material
21:35:23 CLIENT DEBUG    Registering DCC type Armature
21:35:23 CLIENT DEBUG    Registering DCC type Action
21:35:23 CLIENT DEBUG    Registering DCC type World
21:35:23 CLIENT DEBUG    Registering DCC type MetaBall
21:35:23 CLIENT DEBUG    Registering DCC type Lattice
21:35:23 CLIENT DEBUG    Registering DCC type LightProbeSphere
21:35:23 CLIENT DEBUG    Registering DCC type LightProbePlane
21:35:23 CLIENT DEBUG    Registering DCC type LightProbeVolume
21:35:23 CLIENT DEBUG    Registering DCC type Speaker
21:35:23 CLIENT DEBUG    Registering DCC type VectorFont
21:35:23 CLIENT DEBUG    Registering DCC type Sound
21:35:23 CLIENT DEBUG    Registering DCC type WindowsPath
21:35:23 CLIENT DEBUG    Registering DCC type PosixPath
21:35:23 CLIENT DEBUG    Registering DCC type ShaderNodeTree
21:35:23 CLIENT DEBUG    Registering DCC type GeometryNodeTree
21:35:23 CLIENT DEBUG    Registering DCC type WoodTexture
21:35:23 CLIENT DEBUG    Registering DCC type VoronoiTexture
21:35:23 CLIENT DEBUG    Registering DCC type StucciTexture
21:35:23 CLIENT DEBUG    Registering DCC type NoiseTexture
21:35:23 CLIENT DEBUG    Registering DCC type MusgraveTexture
21:35:23 CLIENT DEBUG    Registering DCC type MarbleTexture
21:35:23 CLIENT DEBUG    Registering DCC type MagicTexture
21:35:23 CLIENT DEBUG    Registering DCC type ImageTexture
21:35:23 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
21:35:23 CLIENT DEBUG    Registering DCC type CloudsTexture
21:35:23 CLIENT DEBUG    Registering DCC type BlendTexture
21:35:23 CLIENT DEBUG    Registering DCC type ParticleSettings
21:35:23 CLIENT DEBUG    Registering DCC type Volume
21:35:23 CLIENT DEBUG    Registering DCC type GreasePencil
21:35:23 CLIENT DEBUG    Committed b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:23 CLIENT DEBUG    Clearing 1 dependencies.
21:35:23 SERVER DEBUG    Committed b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:23 CLIENT DEBUG    found dependencies: [bpy.data.armatures['Esqueleto']]
21:35:23 SERVER DEBUG    Receiving snapshot 1/7
21:35:23 CLIENT DEBUG    Committed 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:23 CLIENT DEBUG    found dependencies: []
21:35:23 SERVER DEBUG    Committed 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:23 SERVER DEBUG    Receiving snapshot 2/7
21:35:23 CLIENT DEBUG    Committed 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:23 CLIENT DEBUG    Clearing 1 dependencies.
21:35:23 SERVER DEBUG    Committed 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:23 CLIENT DEBUG    found dependencies: [bpy.data.cameras['Cámara']]
21:35:23 SERVER DEBUG    Receiving snapshot 3/7
21:35:23 CLIENT DEBUG    Committed 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:23 CLIENT DEBUG    Clearing 2 dependencies.
21:35:23 SERVER DEBUG    Committed 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:23 CLIENT DEBUG    found dependencies: [bpy.data.objects['Esqueleto'], bpy.data.objects['Cámara']]
21:35:23 SERVER DEBUG    Receiving snapshot 4/7
21:35:23 CLIENT DEBUG    Committed b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:23 CLIENT DEBUG    found dependencies: []
21:35:23 SERVER DEBUG    Committed b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:23 SERVER DEBUG    Receiving snapshot 5/7
21:35:23 CLIENT DEBUG    Committed 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:23 CLIENT DEBUG    Clearing 2 dependencies.
21:35:23 SERVER DEBUG    Committed 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:23 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
21:35:23 SERVER DEBUG    Receiving snapshot 6/7
21:35:23 CLIENT DEBUG    Committed fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:23 SERVER DEBUG    Committed fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:23 SERVER DEBUG    Receiving snapshot 7/7
21:35:23 CLIENT INFO     Registering timers
21:35:23 CLIENT DEBUG    Register ClientUpdate
21:35:23 CLIENT DEBUG    Register DynamicRightSelectTimer
21:35:23 CLIENT DEBUG    Register ApplyTimer
21:35:23 CLIENT DEBUG    Timer SessionStatusUpdate already registered
21:35:23 CLIENT DEBUG    Timer SessionUserSync already registered
21:35:23 CLIENT DEBUG    Timer SessionListenTimer already registered
21:35:23 CLIENT DEBUG    Register LiveSyncTimer
21:35:23 CLIENT DEBUG    Flushing history
21:35:23 SERVER INFO     Done
21:35:23 CLIENT DEBUG    Update selection
21:35:23 CLIENT INFO     Live Sync: session endpoint 127.0.0.1:5556 (role=HOST broadcaster)
21:35:23 CLIENT INFO     Live Sync: broadcasting on port 5556
21:35:23 CLIENT INFO     Live Sync: start on 1 bone(s) of 'Esqueleto' at frame 1 (0 viewer(s) connected)
21:35:28 SERVER DEBUG    Processing logging request from Cliente
21:35:28 SERVER INFO     Cliente logged in.
21:35:28 SERVER INFO     Cliente - Snapshot : Pushing nodes catalog
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:28 SERVER DEBUG    Cliente - Snapshot : pushing node b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:28 SERVER INFO     Cliente - Snapshot : done.
21:35:32 CLIENT INFO     Live Sync: depsgraph batch Armature:Esqueleto, Object:Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:32 CLIENT DEBUG    Evaluate Esqueleto
21:35:35 CLIENT INFO     Live Sync: depsgraph batch Armature:Esqueleto, Object:Cámara, Object:Esqueleto, Scene:Scene
21:35:35 CLIENT DEBUG    Evaluate Cámara
21:35:35 CLIENT DEBUG    Evaluate Esqueleto
21:35:35 CLIENT DEBUG    Evaluate Esqueleto
21:35:35 CLIENT DEBUG    Evaluate Scene
21:35:35 CLIENT DEBUG    Clearing 2 dependencies.
21:35:35 CLIENT DEBUG    found dependencies: [bpy.data.collections['Collection'], bpy.data.worlds['World']]
21:35:35 CLIENT DEBUG    Nothing to commit on node fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:35 CLIENT DEBUG    Nothing to push
21:35:36 CLIENT INFO     Live Sync: depsgraph batch Armature:Esqueleto, Object:Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:36 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT INFO     Live Sync: depsgraph batch Armature:Esqueleto, Object:Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:39 CLIENT DEBUG    Evaluate Esqueleto
21:35:40 CLIENT INFO     Live Sync: depsgraph batch Armature:Esqueleto, Object:Esqueleto
21:35:40 CLIENT DEBUG    Evaluate Esqueleto
21:35:40 CLIENT DEBUG    Evaluate Esqueleto
21:35:42 SERVER DEBUG    Router.send: unknown/dead identity b'z/U\x95\x97\xe7Jj\xa0\xab\xe1*s\xf7\xc1\x9f', dropping message
21:35:42 SERVER DEBUG    Router.send: unknown/dead identity b'z/U\x95\x97\xe7Jj\xa0\xab\xe1*s\xf7\xc1\x9f', dropping message
21:35:43 CLIENT INFO     Exiting session, reason user
21:35:43 CLIENT INFO     Live Sync: broadcaster stopped
```

Cliente

```log
21:35:28 CLIENT DEBUG    Registering DCC type Object
21:35:28 CLIENT DEBUG    Registering DCC type Mesh
21:35:28 CLIENT DEBUG    Registering DCC type Camera
21:35:28 CLIENT DEBUG    Registering DCC type Collection
21:35:28 CLIENT DEBUG    Registering DCC type SurfaceCurve
21:35:28 CLIENT DEBUG    Registering DCC type Curve
21:35:28 CLIENT DEBUG    Registering DCC type TextCurve
21:35:28 CLIENT DEBUG    Registering DCC type Image
21:35:28 CLIENT DEBUG    Registering DCC type SpotLight
21:35:28 CLIENT DEBUG    Registering DCC type PointLight
21:35:28 CLIENT DEBUG    Registering DCC type AreaLight
21:35:28 CLIENT DEBUG    Registering DCC type SunLight
21:35:28 CLIENT DEBUG    Registering DCC type Scene
21:35:28 CLIENT DEBUG    Registering DCC type Material
21:35:28 CLIENT DEBUG    Registering DCC type Armature
21:35:28 CLIENT DEBUG    Registering DCC type Action
21:35:28 CLIENT DEBUG    Registering DCC type World
21:35:28 CLIENT DEBUG    Registering DCC type MetaBall
21:35:28 CLIENT DEBUG    Registering DCC type Lattice
21:35:28 CLIENT DEBUG    Registering DCC type LightProbeSphere
21:35:28 CLIENT DEBUG    Registering DCC type LightProbePlane
21:35:28 CLIENT DEBUG    Registering DCC type LightProbeVolume
21:35:28 CLIENT DEBUG    Registering DCC type Speaker
21:35:28 CLIENT DEBUG    Registering DCC type VectorFont
21:35:28 CLIENT DEBUG    Registering DCC type Sound
21:35:28 CLIENT DEBUG    Registering DCC type WindowsPath
21:35:28 CLIENT DEBUG    Registering DCC type PosixPath
21:35:28 CLIENT DEBUG    Registering DCC type ShaderNodeTree
21:35:28 CLIENT DEBUG    Registering DCC type GeometryNodeTree
21:35:28 CLIENT DEBUG    Registering DCC type WoodTexture
21:35:28 CLIENT DEBUG    Registering DCC type VoronoiTexture
21:35:28 CLIENT DEBUG    Registering DCC type StucciTexture
21:35:28 CLIENT DEBUG    Registering DCC type NoiseTexture
21:35:28 CLIENT DEBUG    Registering DCC type MusgraveTexture
21:35:28 CLIENT DEBUG    Registering DCC type MarbleTexture
21:35:28 CLIENT DEBUG    Registering DCC type MagicTexture
21:35:28 CLIENT DEBUG    Registering DCC type ImageTexture
21:35:28 CLIENT DEBUG    Registering DCC type DistortedNoiseTexture
21:35:28 CLIENT DEBUG    Registering DCC type CloudsTexture
21:35:28 CLIENT DEBUG    Registering DCC type BlendTexture
21:35:28 CLIENT DEBUG    Registering DCC type ParticleSettings
21:35:28 CLIENT DEBUG    Registering DCC type Volume
21:35:28 CLIENT DEBUG    Registering DCC type GreasePencil
21:35:28 CLIENT INFO     Adding remote origin (localhost:5555)
21:35:28 CLIENT INFO     Detecting realtime remote origin
21:35:28 CLIENT DEBUG    Register SessionListenTimer
21:35:28 CLIENT DEBUG    Register SessionStatusUpdate
21:35:28 CLIENT DEBUG    Register SessionUserSync
21:35:28 CLIENT INFO     Snapshot: request init
21:35:28 CLIENT INFO     client init
21:35:28 CLIENT DEBUG    Snapshot : request node fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:28 CLIENT DEBUG    Committed fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:28 CLIENT DEBUG    Snapshot : request node 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:28 CLIENT DEBUG    Committed 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:28 CLIENT DEBUG    Snapshot : request node b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:28 CLIENT DEBUG    Committed b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:28 CLIENT DEBUG    Snapshot : request node 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:28 CLIENT DEBUG    Committed 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:28 CLIENT DEBUG    Snapshot : request node 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:28 CLIENT DEBUG    Committed 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:28 CLIENT DEBUG    Snapshot : request node 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:28 CLIENT DEBUG    Committed 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:28 CLIENT DEBUG    Snapshot : request node b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:28 CLIENT DEBUG    Committed b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:28 CLIENT INFO     Snapshot : Applying 0 late updates.
21:35:28 CLIENT INFO     Snapshot : done.
21:35:28 CLIENT INFO     Intializing the scene
21:35:28 CLIENT INFO     Adoption pass: 1 adopted, 0 homonyms skipped
21:35:28 CLIENT INFO     Instantiating nodes
21:35:28 CLIENT INFO     Applying nodes
21:35:28 CLIENT DEBUG    Applying 4d841b7e-d9a6-4d91-a974-b097dc6d18b2
21:35:28 CLIENT DEBUG    Applying b47ec442-9ccc-4a78-ac97-d2edb290c4c2
21:35:28 CLIENT DEBUG    Applying 64ebcf8d-3a1f-41da-b6b9-9883500e4b1e
21:35:28 CLIENT INFO     Live Sync: BlObject.load on 'Cámara' (uuid '64ebcf8d-3a1f-41da-b6b9-9883500e4b1e', dump name 'Cámara', dump uuid '64ebcf8d-3a1f-41da-b6b9-9883500e4b1e')
21:35:28 CLIENT DEBUG    Applying 783e8ddd-46e0-4843-a57f-92c572d6f579
21:35:28 CLIENT INFO     Live Sync: BlObject.load on 'Esqueleto' (uuid '783e8ddd-46e0-4843-a57f-92c572d6f579', dump name 'Esqueleto', dump uuid '783e8ddd-46e0-4843-a57f-92c572d6f579')
21:35:28 CLIENT DEBUG    Applying 8a0023c1-9034-4bc2-aaf1-02bbaf8293ef
21:35:28 CLIENT DEBUG    Applying b9c74899-13ee-4705-b185-3c46075f8fe7
21:35:28 CLIENT DEBUG    Flushing history
21:35:28 CLIENT DEBUG    Applying fb179a93-729c-4bd9-9f77-c6479f7e9349
21:35:28 CLIENT DEBUG    Flushing history
21:35:28 CLIENT INFO     Adoption complete: 1 adoptados, 6 creados, 0 renombrados
21:35:28 CLIENT INFO     Registering timers
21:35:28 CLIENT DEBUG    Register ClientUpdate
21:35:28 CLIENT DEBUG    Register DynamicRightSelectTimer
21:35:28 CLIENT DEBUG    Register ApplyTimer
21:35:28 CLIENT DEBUG    Timer SessionStatusUpdate already registered
21:35:28 CLIENT DEBUG    Timer SessionUserSync already registered
21:35:28 CLIENT DEBUG    Timer SessionListenTimer already registered
21:35:28 CLIENT DEBUG    Register LiveSyncTimer
21:35:28 CLIENT DEBUG    Flushing history
21:35:28 CLIENT INFO     Live Sync: session endpoint localhost:5556 (role=VIEWER receiver)
21:35:28 CLIENT INFO     Live Sync: connected to localhost:5556
21:35:28 CLIENT INFO     Live Sync: update arrived with no start for 'Hueso' of 'Esqueleto'; rebuilt the overlay at frame 1
21:35:28 CLIENT INFO     Live Sync: 'Esqueleto' has no usable Action/slot; created temporary Action 'TL_pose_overlay_Esqueleto' (D-60)
21:35:28 CLIENT INFO     Live Sync: keying 'Hueso' in QUATERNION mode -> rotation_quaternion (3 channel group(s) at frame 1)
21:35:28 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:28 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Armature:Esqueleto, Object:Cámara, Object:Esqueleto, Scene:Scene
21:35:28 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:28 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:29 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:29 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:29 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:29 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:30 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:30 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:30 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:31 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:31 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:31 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:32 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:32 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:32 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:33 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:33 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:33 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:34 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:34 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:34 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:35 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:35 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:35 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:36 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:36 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:36 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:37 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:37 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:37 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:38 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:38 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:38 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:39 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:39 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:39 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:40 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:40 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:40 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:41 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:41 CLIENT INFO     Live Sync: depsgraph batch Action:TL_pose_overlay_Esqueleto, Object:Esqueleto
21:35:41 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:41 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:42 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:42 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:42 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:42 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:42 CLIENT INFO     Live Sync: viewer applied 1/1 message(s) [update=1]
21:35:42 CLIENT INFO     Live Sync: Action 'TL_pose_overlay_Esqueleto' rejected - no uuid stamped on it
21:35:42 CLIENT DEBUG    Ignoring distant update of ['783e8ddd-46e0-4843-a57f-92c572d6f579']
21:35:42 CLIENT INFO     Exiting session, reason user
21:35:42 CLIENT DEBUG    Live Sync: connection lost ([WinError 10053] Se ha anulado una conexión establecida por el software en su equipo host)
21:35:42 CLIENT INFO     Live Sync: receiver stopped
```
