> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# Playnite Hub
- URL: https://blog.maykcoisa.com.br/en/playnite-hub-app/
- Published: 2026-08-22T12:50:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: My devices share one account for games, playtime and saves.
- Author: Maycon Rocha
- Tags: Products, #area-en-game-library, #rotulo-en-1-462-games-2-devices, #rotulo-en-playtime-added-up-per-device, #rotulo-en-pt-en-es, #par-playnite-hub, #traduzido, #en

[See the live product](https://playnite-hub.web.app/?ref=localhost)

## The problem

I play on two machines, a PC and a handheld, and I use Playnite to gather the libraries from several stores into one interface. The catch is that Playnite is a desktop program: each install keeps its own history, on its own disk. In practice that means the same game carries two playtime counts that never add up, that the end of the year produces two partial recaps and no real one, that a save stays locked to the machine where it was made, and that checking the library from a phone, standing in line at the store, is simply not on the table. I had already attacked pieces of this with extensions inside Playnite itself, including an annual retrospective I published for the community, and that is where the ceiling became obvious: an extension sees the machine it runs on, and the problem was precisely what happens between machines.

the pain I felt as a userwhat I builtPlaytime counted per machinehandheld and PC never added upSessions added up in the accounteach device sends its own shareThe year in two recapseach install reads only its own diskA recap of the whole yearthe reading leaves the disk, joins the accountSave locked to one deviceswitching machines meant starting overSave vaultthe backup from one machine reaches the otherThe extension stays in Playnite, but the hub is what reads and adds up, and it opens on a phone.

## The solution

Playnite Hub takes the library off the disk and puts it in an account. Each device has its own key, generated on the site and pasted into the extension, and it sends the hub the library and the sessions Playnite was already recording there; the server keeps each device's share separate and adds them up. What the site shows is a single library, with a profile per game, session by session history split per device, the year in review, an exportable tier list, a wishlist whose price and release date are tracked on their own, and a vault where the saves from one machine are within reach of the other. It opens on desktop, tablet and phone, in Portuguese, English and Spanish.

## The delivery

- I picked the reference by its gaps, not by what it does well. Your Gamer Profile builds a good looking gamer profile, and the three things it does not do became my product: it does not show sessions, it repeats the same game once per store instead of treating it as one game, and it sends nothing back to the program the data came from. Copying what a reference gets right is easy, but the product space was in what it leaves out.
- I built the whole interface before there was any server, database or login. The app read a file generated from whatever Playnite leaves readable on disk, and only once the screens were settled did I write schema, authentication and syncing. I did not know how far I would take the project, and designing a database for a screen that can still change is the kind of work you throw away whole.
- A field the source cannot inform shows up empty, with a notice, never filled in by estimate. Genre, completion status and platform stayed out while the extension did not send them. Guessing would have made the screen prettier and the library dishonest, and nobody audits fourteen hundred games to find where the lie is.
- I treated every device as the authority over its own share, with the server only adding things up. That settles three things at once: resending the same batch never doubles anyone's hours, the handheld's key can be revoked without taking the PC down, and the charts can show how much of each game happened on each machine, which is the information I wanted from the start.
- I moved cover art from the person's responsibility to the system's after measuring the actual size of the hole: out of one thousand four hundred and sixty two games, one thousand one hundred and twenty five had no cover, almost all of them emulation, which no storefront knows. There used to be a button in Settings to fetch art, and a button someone has to discover and press is our failure handed to them as a gift. The search became a nightly server routine, on the product's own credentials.
- I drew the paid boundary with the simplest rule I could defend: storing a save costs money, getting back what is already yours does not. Listing, downloading and restoring stay open even with the plan expired. A subscription that holds someone's backup hostage the moment they stop paying solves short term conversion and destroys the only thing that makes anyone trust years of saves to a third party service.
- I made phone and tablet a requirement rather than polish, because I found out by using it that below one thousand and twenty four pixels the app had no navigation at all: opening it on a phone led to a screen with no way out. It became a top bar, a drawer and a bottom bar, with a minimum touch target guaranteed by a style rule instead of by discipline screen by screen.
- I discontinued my own retrospective extension once the hub did the same job better. It stays installed and working for whoever already has it, with a clear notice in the repository saying where to go and why. Keeping two places doing the same reading, one of them condemned to see half the hours, would have been comfortable for me and confusing for everyone else.

## Results

The hub is live, with the library from both devices arriving on its own through the extension, and the question that started the project finally has an answer: how much have I played of this, all of it together. The product lesson I carry into work is about boundaries and about cutting. Boundaries, because settling what is paid with a rule I can explain in one sentence was worth more than any pricing table. And cutting, because discontinuing an extension I wrote and published myself was harder than building the next feature, and it is exactly the kind of decision that gets expensive when postponed. The limits stay honest: billing is not switched on yet, the user base today is me and whoever I invite, and pushing collections back into Playnite remains a direction, not a finished thing.