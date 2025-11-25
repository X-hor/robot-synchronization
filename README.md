⚙️ Stage 1 — Understanding and Setup :
    🎯 Goal:

        - Understand threads
        - Understand semaphores
        - Create folder structure
        - Test Python environment

⚙️ Stage 2 — Design the Simulation Logic
    🎯 Goal:

        - Design grid
        - Create Robot class
        - Implement random movement
        - Integrate and test


    Step 1: Design the Grid 🧩
    💡 Concept :
        The grid is a shared 2D matrix representing the workspace.
        Each cell can contain one robot or be empty.
    
    Step 2: Create the Robot Class (Threaded) 🤖
    💡 Concept :

        Each robot:

        Runs as a separate thread

        Chooses a random direction each time

        Moves if the new cell is free

        Stops after N moves

⚙️ Stage 3 — Synchronization and Movement

    🎯 Goal :

        Improve your multi-threaded robot simulation by:
        - Making robot movement fully thread-safe
        - Preventing collisions and deadlocks
        - Adding a centralized display thread (so robots don’t redraw at the same time)

    # Understanding the Problem : 

        Right now:

        Each robot updates the grid and calls display().

        If two robots move at the same time → their print outputs may mix or “flicker”.

        It’s possible (though rare) for deadlocks to happen if two robots each hold a lock and try to acquire the other’s.

    We’ll fix both issues in this stage.

    Step 1 : Centralized Display Thread 
    💡 Concept :

        Instead of every robot printing the grid, we’ll:

        - Create one thread whose job is to refresh the screen at a regular interval.
        - Robots only update the grid, not the display.
        - This ensures synchronized, clean updates.
    
    Step 2 : Movement Synchronization
    💡 Concept :

        Let’s ensure robots never deadlock and never occupy the same cell.(✅ Safe Locking Strategy)
        When a robot wants to move:

            - Try to acquire() the target cell’s lock (non-blocking).
            - If it can’t, just skip that move and try again later.
            - Always release the old cell’s lock immediately after moving.

    Step 3 : Global Simulation Control
    💡 Concept :

        give the Grid a shared counter of active robots, so we know when the simulation ends.


⚙️ Stage 4 — GUI with Pygame 
    🎯 Goal :

        Use Pygame to visualize the 2D grid where:

            - Each robot moves randomly and smoothly
            - Each cell can hold only one robot
            - You can watch the synchronization live


    