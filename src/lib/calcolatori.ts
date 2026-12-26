// Elenco dei calcolatori: pagina /calcolatori/ e riquadro "Fai il conto" nelle guide collegate.
// `argomenti`: se l'id di una guida contiene una di queste parole, la guida mostra il riquadro.
export const CALCOLATORI = [
  {
    href: '/calcolatori/interesse-composto/',
    titolo: 'Interesse composto: quanto crescono i tuoi soldi',
    descrizione: 'Capitale iniziale, versamento al mese, tasso e anni: quanto diventano, quanto è merito degli interessi e quanto resta dopo le tasse.',
    argomenti: ['interesse-composto', 'pac-piano', 'etf-accumulazione', 'investire-con-pochi', 'investire-per-i-figli', 'fondi-comuni'],
  },
  {
    href: '/calcolatori/rendimento-buoni-fruttiferi-postali/',
    titolo: 'Quanto rende il mio buono postale',
    descrizione: 'Il valore finale di un buono fruttifero postale, già tolti il 12,5% di tasse e il bollo dello 0,2%. Anno per anno.',
    argomenti: ['buoni-fruttiferi', 'buoni-postali', 'investire-per-i-figli'],
  },
  {
    href: '/calcolatori/interessi-libretto-postale/',
    titolo: 'Interessi del libretto postale',
    descrizione: 'Quanto guadagni davvero sul libretto, sulle somme libere o in un\'offerta vincolata, dopo il 26% di tasse e il bollo.',
    argomenti: ['libretto-postale', 'supersmart', 'investire-per-i-figli', 'fondo-di-emergenza'],
  },
  {
    href: '/calcolatori/imposta-di-bollo/',
    titolo: 'Imposta di bollo: buoni, libretto, conto deposito',
    descrizione: 'Quanto paghi ogni anno di bollo su buoni postali, libretti, conto corrente, conto deposito e titoli. Con la soglia dei 5.000 euro.',
    argomenti: ['imposta-di-bollo', 'buoni-fruttiferi', 'libretto-postale', 'conto-deposito', 'conto-titoli', 'btp-o-conto-deposito'],
  },
];

export const calcolatoriPerGuida = (idGuida: string) => CALCOLATORI.filter((c) => c.argomenti.some((a) => idGuida.includes(a)));
