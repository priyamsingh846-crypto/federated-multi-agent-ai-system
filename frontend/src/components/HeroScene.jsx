import { Canvas, useFrame } from "@react-three/fiber";
import { Stars, Sparkles, Float } from "@react-three/drei";
import { useRef } from "react";


/* =========================================================
   AI CORE
========================================================= */

function AICore() {

  const coreRef = useRef();

  useFrame((_, delta) => {

    if (coreRef.current) {

      coreRef.current.rotation.y += delta * 0.18;

      coreRef.current.rotation.x += delta * 0.015;

    }

  });


  return (

    <group ref={coreRef}>


      {/* =================================================
          OUTER ATMOSPHERE
      ================================================= */}

      <mesh>

        <sphereGeometry
          args={[1.65, 48, 48]}
        />

        <meshBasicMaterial
          color="#008cff"
          transparent
          opacity={0.035}
        />

      </mesh>


      {/* =================================================
          MAIN CORE
      ================================================= */}

      <mesh>

        <sphereGeometry
          args={[1.28, 64, 64]}
        />

        <meshStandardMaterial

          color="#087cff"

          emissive="#006eff"

          emissiveIntensity={2.5}

          metalness={0.82}

          roughness={0.16}

          transparent

          opacity={0.70}

        />

      </mesh>


      {/* =================================================
          NETWORK GRID
      ================================================= */}

      <mesh>

        <sphereGeometry
          args={[1.32, 28, 28]}
        />

        <meshBasicMaterial

          color="#00d9ff"

          wireframe

          transparent

          opacity={0.48}

        />

      </mesh>


      {/* =================================================
          INNER ENERGY
      ================================================= */}

      <mesh>

        <sphereGeometry
          args={[1.05, 32, 32]}
        />

        <meshBasicMaterial

          color="#159cff"

          transparent

          opacity={0.12}

        />

      </mesh>


      {/* =================================================
          CYAN ORBIT
      ================================================= */}

      <mesh
        rotation={[
          Math.PI / 2,
          0,
          0
        ]}
      >

        <torusGeometry
          args={[
            1.52,
            0.018,
            12,
            128
          ]}
        />

        <meshBasicMaterial
          color="#00e5ff"
        />

      </mesh>


      {/* =================================================
          PURPLE ORBIT
      ================================================= */}

      <mesh

        rotation={[
          Math.PI / 2.7,
          0.35,
          0.2
        ]}

      >

        <torusGeometry

          args={[
            1.62,
            0.015,
            12,
            128
          ]}

        />

        <meshBasicMaterial
          color="#a855f7"
        />

      </mesh>


      {/* =================================================
          BLUE ORBIT
      ================================================= */}

      <mesh

        rotation={[
          0.55,
          Math.PI / 2,
          0
        ]}

      >

        <torusGeometry

          args={[
            1.56,
            0.012,
            12,
            128
          ]}

        />

        <meshBasicMaterial
          color="#238cff"
        />

      </mesh>


      {/* =================================================
          CENTRAL CORE
      ================================================= */}

      <mesh>

        <sphereGeometry
          args={[
            0.13,
            32,
            32
          ]}
        />

        <meshBasicMaterial
          color="#ffffff"
        />

      </mesh>


      {/* =================================================
          CENTRAL GLOW
      ================================================= */}

      <mesh>

        <sphereGeometry
          args={[
            0.30,
            32,
            32
          ]}
        />

        <meshBasicMaterial

          color="#00d9ff"

          transparent

          opacity={0.10}

        />

      </mesh>

    </group>

  );

}


/* =========================================================
   AGENT ENERGY NODE
========================================================= */

function AgentNode({
  position,
  color
}) {

  const nodeRef = useRef();


  useFrame((_, delta) => {

    if (nodeRef.current) {

      nodeRef.current.rotation.y +=
        delta * 0.7;

    }

  });


  return (

    <group
      ref={nodeRef}
      position={position}
    >


      {/* Outer glow */}

      <mesh>

        <sphereGeometry
          args={[
            0.25,
            24,
            24
          ]}
        />

        <meshBasicMaterial

          color={color}

          transparent

          opacity={0.08}

        />

      </mesh>


      {/* Main node */}

      <mesh>

        <sphereGeometry
          args={[
            0.10,
            24,
            24
          ]}
        />

        <meshBasicMaterial
          color={color}
        />

      </mesh>

    </group>

  );

}


/* =========================================================
   HERO SCENE
========================================================= */

function HeroScene() {

  return (

    <div className="hero-canvas-wrap">

      <Canvas

        camera={{
          position: [0, 0, 8],
          fov: 42
        }}

        dpr={[
          1,
          1.6
        ]}

        gl={{
          antialias: true,
          alpha: true
        }}

      >


        {/* =================================================
            LIGHTING
        ================================================= */}

        <ambientLight
          intensity={0.55}
        />


        <pointLight

          position={[
            3,
            2,
            4
          ]}

          intensity={10}

          color="#00aaff"

        />


        <pointLight

          position={[
            -3,
            -2,
            3
          ]}

          intensity={6}

          color="#7c3aed"

        />


        {/* =================================================
            STARFIELD
        ================================================= */}

        <Stars

          radius={90}

          depth={70}

          count={3500}

          factor={2.4}

          saturation={0}

          fade

          speed={0.25}

        />


        {/* =================================================
            FLOATING PARTICLES
        ================================================= */}

        <Sparkles

          count={120}

          scale={[
            7,
            4.5,
            5
          ]}

          size={1.4}

          speed={0.18}

        />


        {/* =================================================
            MAIN AI CORE
        ================================================= */}

        <Float

          speed={1}

          rotationIntensity={0.04}

          floatIntensity={0.12}

        >

          <group

            position={[
              0,
              -1.35,
              0
            ]}

            scale={0.92}

          >

            <AICore />

          </group>

        </Float>


        {/* =================================================
            TRAFFIC AGENT
        ================================================= */}

        <AgentNode

          position={[
            -2.65,
            -0.85,
            0.2
          ]}

          color="#00e5ff"

        />


        {/* =================================================
            WEATHER AGENT
        ================================================= */}

        <AgentNode

          position={[
            0,
            1.05,
            0.2
          ]}

          color="#60a5fa"

        />


        {/* =================================================
            EMERGENCY AGENT
        ================================================= */}

        <AgentNode

          position={[
            2.65,
            -0.85,
            0.2
          ]}

          color="#f43f5e"

        />

      </Canvas>

    </div>

  );

}


export default HeroScene;