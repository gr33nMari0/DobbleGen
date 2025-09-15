# DobbleGen

*Dobble card generation for use in web and algorithm PoC for PC - to be used in a custom Dobble game 😊*
[Link to updated Notion docs here.](https://versed-straw-d12.notion.site/DobbleGen-26e8ebbf05f980928f46fd7e27d591a0)

### Task Specification

My goal is to create an online game website for Dobble. To do this, I want to write an algorithm that can compute the set of cards, given the set of symbols and a count of symbols per card. It needs to be either precomputed, or minimal in computational complexity. Then, it’ll be fun to put together a live websockets-powered game, or allow solo play (noting [the mathematical ramifications of solo-games when certain cards are removed](/Documentation/Finite%20Projective%20Planes%20(With%20Lekh%20Bahtia)%2026f8ebbf05f980e3942bc4586e5d7b6d.md))

### Dobble Card Game Specification

- Symbol List: [https://www.markporthouse.net/spot-it-dobble-symbol-list](https://www.markporthouse.net/spot-it-dobble-symbol-list)
- Rules: https://www.connexxion24.com/downloads/anleitungen/Anleitung---english-Dobble-18834-doc-2.pdf https://www.mindware.orientaltrading.com/pdf/instructions/52095.pdf
- Play online: https://en.boardgamearena.com/gamepanel?game=dobble

### Discussions and Approaches

[**Initial Mental Model (Pete + ChatGPT)**](/Documentation/Initial%20Mental%20Model%20(Pete%20+%20ChatGPT)%2026f8ebbf05f980a39de6d3a02ffc2152.md)

[Finite Projective Planes (With Lekh Bahtia)](/Documentation/Finite%20Projective%20Planes%20(With%20Lekh%20Bahtia)%2026f8ebbf05f980e3942bc4586e5d7b6d.md)