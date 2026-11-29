# Research Proposal: Playlist Ordering

Angel Moncayo, Anderson Jones, Zach Penn

## 1. Problem

**What are we investigating?** The ordering of playlists.

**Why is it interesting?** Decision-based placement of tracks reduces the need to skip to a
more desired track.

**How will we investigate it?** By running three algorithms (brute force, genetic, and local
search) on song data and comparing their runtime and solution quality as playlist size changes.

**What is the problem?** Given a set of songs, find the order that makes the playlist flow as
smoothly as possible. Each song has its own sound (tempo/BPM, key, energy). The goal is to
minimize harsh jumps between songs and emphasize smooth transitions.

**Input.** The list of songs in a playlist with each song's BPM, key, and energy. These
measurements give a transition value between two songs; the bigger the difference, the rougher
the transition.

**Valid solution.** An ordering that includes every song exactly once, with no repeats and no
missing songs, with optimized transitions.

**Better solution.** Smoother transitions from song to song across the playlist.

**Minimize or maximize?** Minimize the total transition cost.

**Real-world use.** Playlists for events, such as a DJ building a set where good flow and
similar songs in groups avoid ruining the tempo. Streaming services such as Spotify do this with
features like auto mix and smart shuffle.

**Small example.** Songs at 90, 128, 95, and 125 BPM:
- 90 → 95 → 125 → 128: 5 + 30 + 3 = 38
- 90 → 128 → 95 → 125: 38 + 33 + 30 = 101

The first ordering has less change in BPM from song to song, so it is smoother.

## 2. Why This Problem?

We all listen to music often and tend to skip songs that don't fit the mood of the moment. The
more songs a playlist has, the more possible orders there are, and that number grows extremely
fast. A simpler process for ordering a playlist lets users keep playlists of any size organized
in a good track sequence. Solving it efficiently matters because playlist ordering affects user
experience, satisfaction, and choice fatigue, so it needs to be solved quickly and accurately.

## 3. Brute-Force Approach

Generate every possible order of the songs and pick the best-scoring sequence. There are n!
orderings: 5 songs give 120, 10 songs give 3,628,800, and 15 songs give about 1.3 trillion. Each
ordering takes n−1 additions to score. Brute force becomes impractical as playlists grow, and
most playlists have about 50 songs.

## 4. Genetic Algorithm

(Skipped in the original proposal per instructions.)

## 5. Proposed Third Algorithm: Local Search

**How it works.** Start with a simple heuristic solution, move iteratively to neighboring
solutions, evaluate each neighbor with a specific criterion, move to a better neighbor if one
exists, and repeat until a stopping condition is reached.

**Why it is appropriate.** The traveling salesman problem is very similar to ours, with songs as
cities and transition cost as distance. A good-enough answer suits this problem because there is
no single correct playlist; tastes vary. We can also set the stopping criteria ourselves.

**How it differs from brute force.** Brute force is exhaustive and always finds the best
solution; local search may explore only a small number of possibilities as long as it finds a
good enough solution.

## 6. Research Questions

1. How does playlist size affect the runtime and solution quality of brute force, genetic, and
   local search algorithms?
2. How does re-randomizing the local search when a local optimum is reached affect the precision
   of the solution?

## 7. Experimental Plan

Measure input size, execution time, solution quality, and success rate. Test playlists of
increasing size. Brute force runs on the smaller playlists. The other algorithms involve
randomness, so each runs at least 30 times per playlist size and results are averaged.

## 8. Expected Challenges

- **Stopping criteria** for the genetic and local search algorithms: there is no definitive best
  playlist because preferences differ, so the criteria may change during the project.
- **Test data:** finding data that is relevant to all three algorithms may be challenging.

## 9. Sources

- https://www.geeksforgeeks.org/dsa/genetic-algorithms/
- https://en.wikipedia.org/wiki/Local_search_(optimization)
- https://en.wikipedia.org/wiki/Brute-force_search
- Pauws, S., Verhaegh, W., & Vossen, M. (2006). Fast Generation of Optimal Music Playlists using
  Local Search. ISMIR 2006. https://archives.ismir.net/ismir2006/paper/000031.pdf

## 10. Group Expectations

- **Work:** Angel: brute force. Zach: local search. Anderson: genetic algorithm.
- **Meetings:** 1–2 times a week, virtually or in person.
- **Communication:** Discord.
- **Conflicts:** each member logs what they worked on and any conflicts since the last meeting;
  the group reviews and decides from there. If a member is unresponsive for more than a week,
  we contact the professor.
