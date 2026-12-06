| c1 | 32 | 89 | exit 0 | Written | equal (set, bytes, 0700/0600) | 1.01 / 0.06 |
| c2 | 36 | 93 | exit 0 | Written | equal (set, bytes, 0700/0600) | 0.47 / 0.06 |
| c3 | 36 | 93 | exit 0 | Written | equal (set, bytes, 0700/0600) | 0.75 / 0.06 |
| c4 | 35 | 92 | exit 0 | Written | equal (set, bytes, 0700/0600) | 0.50 / 0.06 |
| c5 | 36 | 93 | exit 0 | Written | equal (set, bytes, 0700/0600) | 0.36 / 0.04 |
| c6 | 34 | 91 | exit 0 | Written | equal (set, bytes, 0700/0600) | 0.31 / 0.04 |
| c7 | 46 | 103 | exit 0 | Written | equal (set, bytes, 0700/0600) | 0.52 / 0.10 |
| c8 | 47 | 104 | exit 3 (refused: data-dir socket path is 104 bytes; at most 103) | Refused SocketTooLong { bytes: 104 } | home unchanged | 0.65 / 0.02 |
| c9 | 34 | 91 | exit 3 (refused: data-dir contains a single quote or a control character) | Refused BadCharacter { what: "data folder" } | home unchanged | 0.57 / 0.02 |
| c10 | 35 | 92 | exit 0 | Refused GlobCharacter { what: "data folder" } | home unchanged | 0.89 / 0.04 |
| c11 | 35 | 92 | exit 0 | Refused GlobCharacter { what: "data folder" } | home unchanged | 0.66 / 0.02 |
| c12 | 35 | 92 | exit 0 | Refused GlobCharacter { what: "data folder" } | home unchanged | 0.42 / 0.02 |
