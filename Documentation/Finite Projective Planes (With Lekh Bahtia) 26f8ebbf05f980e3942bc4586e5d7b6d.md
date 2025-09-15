# Finite Projective Planes (With Lekh Bahtia)

### Links

- [https://en.wikipedia.org/wiki/Dobble](https://en.wikipedia.org/wiki/Dobble)
- [https://www.youtube.com/watch?v=VTDKqW_GLkw](https://www.youtube.com/watch?v=VTDKqW_GLkw)

### Summary

- Lekh’s Observations:
    - Finite Projective Planes are unsolved for larger orders, or are solved and proven to not exist (for certain numbers). We read a 2003 paper (arxiv link tbd) which introduced the idea that FPP’s must have a prime-power order and we read that order 10 was explicitly disproven to exist (thus a Dobble game of 11 symbols per card can not exist).
    - The search space is huge. Computationally very difficult to generate these sets.
    - In the wikipedia for (FPP? Dobble?) we read that there was some structure which encoded the relationship between cards and symbols as lines and points on the FPP of order n, where n+1 is the number of symbols on a card. This website went on to an encoding of the FPP as a matrix (recall: incident matrix?).
    - Dobble’s origin is 2009, in France, and we found that there were still open problems surrounding the various large-order finite projective planes.
        - Takeaway: If we are to make this a spot-the-card game (or as Matt from StandUpMaths coined, a monomatching game) then perhaps too many cards are infeasible for gameplay. Certainly too many symbols would be overwhelming!
    
    - Optimising Symbols, Cards, Players
        - When discussing FPP’s, we were looking at how it was possible that in the original Dobble game there were 57 symbols and a FPP which contained 57 lines, yet only 55 cards were included in the game. Matt from StandUpMaths claimed that these two cards were calculable, which I agree with, although this might be a computationally intensive task. However, when we used the Fano plane as an example, representing cards with 3 symbols (6 total Dobble-style cards), we realised that removing a single symbol would lead to a situation where a single player game would no longer work - as there would be a situation where two cards would not have a matching symbol thus making game progression impossible.
        - **This raises the question, for a monomatching game of n-symbol cards with m cards are removed, how many players are needed for there to be uninterrupted play (that is, where no situation occurs where a move cannot be made)?**
        - By extension, how many cards can be removed when x players are playing?

### Follow ups

**Questions Raised**

- Is it unnecessary to seek a version of the Dobble game which maps to the finite projective plane of order 8+? Would this give a game with too many cards or too many symbols?
- What mathematical representation of the game best translates into a computable algorithm? ([Finite Projective Plane, Cyclic Difference Set](https://www.youtube.com/watch?v=VTDKqW_GLkw))
- How can we optimise the generation of cards given a number of symbols?
- If we want to just rip off the existing relationships between cards in the original Dobble Game instead of computing them:
    - What is the best way to represent data for each card so that they can be transcribed?
    - What if we just took a precomputed (or stolen) mapping of symbols:cards and added an arbitrary set of new symbols?
        
        → Lekh’s idea: add 2-3 new symbols to the Dobble Deck, and simply randomly distribute them. This introduces a problem that it is now likely there are two cards with more than one matching symbol (two cards which match already might have been randomly assigned one of the new symbols).
        

**People to Speak to** 

- COMP3600 Algorithms Professors
    - Ahad
    - Marco