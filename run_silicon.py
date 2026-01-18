from ase.build import bulk
from ase.calculators.espresso import Espresso, EspressoProfile
from ase.io import write

# 1. Define Silicon crystal structure
atoms = bulk('Si', 'diamond', a=5.43)

# 2. Define the calculator parameters
input_data = {
    'system': {
        'ecutwfc': 30,
        'ibrav': 0,
    },
}

# 3. Create the "Profile" (Fixed Logic)
# We must pass the 'command' and 'pseudo_dir' directly here now
profile = EspressoProfile(
    command='/usr/bin/pw.x',  # The engine location
    pseudo_dir='pseudo'       # The fuel folder
)

# 4. Set up the Calculator
calc = Espresso(
    profile=profile,
    input_data=input_data,
    kpts=(4, 4, 4),
    pseudopotentials={'Si': 'Si.UPF'} # Filename still goes here
)

atoms.calc = calc
# Create the input file, but do NOT run the calculation
write('test.pwi', atoms, format='espresso-in', 
      input_data=input_data,
      pseudopotentials={'Si': 'Si.UPF'},
      pseudo_dir='pseudo',
      kpts=(4, 4, 4))

print("Input file 'test.pwi' created successfully.")


