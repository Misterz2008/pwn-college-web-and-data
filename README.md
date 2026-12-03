# pwn.college — Talking Web & Dealing with Data

Scripts I wrote while solving two dojos. Kept as they were, not cleaned up.

## talking-web/ (36/36)

| file | what it is |
| --- | --- |
| `for_nc` | the request typed by hand and piped into nc |
| `req.py` | the same request through requests.Session |
| `soket_eth.py` | raw AF_PACKET frame, no TCP stack |
| `dos.py` | 300 threads holding connections open until the server times out |
| `HTTP Cookies (curl).py` | the cookie challenge, done with curl |

What the dojo keeps taking away: the blank line ends the request, a space in the
path breaks the request line, and a cookie is just a header.

## dealing-with-data/ (19/19)

| file | what it is |
| --- | --- |
| `encoding.py` | hex of `hveetgwy` |
| `hex-encoding-ascii.py` | one hex layer, then compare |
| `multi_encoding.py` | four hex layers, prints each one |
| `ff.py` | reverse, then base64, compared against a bitstring |
| `serv.py` | bitstream back to bytes |
| `emojy.py` / `solver_emj.py` / `rgpt` | UTF-16 comparison and the file it reads |
| `a.py` | base64 then reverse |
| `des.py` | reverse then hex |
| `xor.py` / `strings_xor.py` | single-byte XOR, and strxor with a key |

## What actually stuck

The order is the puzzle. Reversed hex is still valid hex, so it decodes into
nonsense unless you reverse first. A bitstring is also valid hex, so bits has
to be tried before hex. And XOR cannot be spotted from the charset at all --
`flagged!` and `$.#%%'&c` are both printable.

Same idea on the wire: HTTP is just bytes, and the server parses them the same
way no matter what client sent them.
