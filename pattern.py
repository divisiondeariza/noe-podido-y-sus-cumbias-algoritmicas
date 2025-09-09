def generate_bass_pattern(dur,
                          prog_midi_notes,
                          note_grades_pattern=[0, 1, 1, 2, 2],
                          dur_pattern=[1, 1/4, 1/4, 1/4, 1/4],
                          amp_pattern=[1, 1, 0, 1, 0]
    ):
    dur_list = dur if isinstance(dur, list) else [dur]*len(prog_midi_notes)
    bass_cycles = [d//2 for d in dur_list]
    notes = [note for chord, lenght in zip(prog_midi_notes, bass_cycles) for note in [chord[i] for i in note_grades_pattern]*lenght]
    durs = [d for lenght in bass_cycles for d in dur_pattern*lenght]
    amps = [a for lenght in bass_cycles for a in amp_pattern*lenght]
    return notes,durs,amps