from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 5
outputQubits = 5
shots = 1024


expected = [(2, 0.07775020678246485),(3, 0.045492142266335814),(5, 0.04052936311000827),(7, 0.03556658395368073),(9, 0.07278742762613731),(10, 0.07030603804797353),(11, 0.02481389578163772),(14, 0.030603804797353185),(15, 0.03722084367245657),(18, 0.01902398676592225),(19, 0.05128205128205128),
(22, 0.0380479735318445),(23, 0.026468155500413565),(24, 0.076095947063689),(25, 0.01488833746898263),(26, 0.055417700578990904),(27, 0.05955334987593052),(28, 0.076095947063689),(29, 0.060380479735318446),(30, 0.06865177832919768),(31, 0.01902398676592225),
]
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Grenoble"
	  
ONE = [0, 1]
ZERO = [1, 0]

TEMPLATE = 'common.solo_circuit.splitting.template.txt'
ORIGINAL_QUBITS = 5
SPLIT = False
def get1L():
	U = QuantumCircuit(4, name="1L")
	U.ry(0.08374803513288498, 0)
	U.x(0)
	U.append(get2LL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get2LR().control(1), [0,1,2,3])
	return U.to_gate()

def get0():
	U = QuantumCircuit(5, name="0")
	U.ry(0.13022716343402863, 0)
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3,4])
	return U.to_gate()

def get3RRR():
	U = QuantumCircuit(2, name="3RRR")
	U.ry(-0.21946978569030762, 0)
	U.x(0)
	U.cry(-0.1154075339436531, 0, 1)
	U.x(0)
	U.cry(-0.6016915440559387, 0, 1)
	return U.to_gate()

def get3LRR():
	U = QuantumCircuit(2, name="3LRR")
	U.ry(1.5707963705062866, 0)
	U.ry(0.09771643579006195, 1)
	return U.to_gate()

def get3LLR():
	U = QuantumCircuit(2, name="3LLR")
	U.ry(-0.06526369601488113, 0)
	U.ry(1.5707963705062866, 1)
	return U.to_gate()

def get3RLL():
	U = QuantumCircuit(2, name="3RLL")
	U.ry(1.5707963705062866, 0)
	U.ry(0.47667065262794495, 1)
	return U.to_gate()

def get2LR():
	U = QuantumCircuit(3, name="2LR")
	U.ry(-0.43847739696502686, 0)
	U.x(0)
	U.append(get3LRL().control(1), [0,1,2])
	U.x(0)
	U.append(get3LRR().control(1), [0,1,2])
	return U.to_gate()

def get3LRL():
	U = QuantumCircuit(2, name="3LRL")
	U.ry(0.13340020179748535, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(-0.49867334961891174, 0, 1)
	return U.to_gate()

def get3RRL():
	U = QuantumCircuit(2, name="3RRL")
	U.ry(0.11673077940940857, 0)
	U.x(0)
	U.cry(-0.7378886342048645, 0, 1)
	U.x(0)
	U.cry(0.03597898781299591, 0, 1)
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(3, name="2RR")
	U.ry(0.04232030734419823, 0)
	U.x(0)
	U.append(get3RRL().control(1), [0,1,2])
	U.x(0)
	U.append(get3RRR().control(1), [0,1,2])
	return U.to_gate()

def get3LLL():
	U = QuantumCircuit(2, name="3LLL")
	U.ry(1.5707963705062866, 0)
	U.ry(-0.26482975482940674, 1)
	return U.to_gate()

def get3RLR():
	U = QuantumCircuit(2, name="3RLR")
	U.ry(1.5707963705062866, 0)
	U.ry(-0.1804651916027069, 1)
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(3, name="2LL")
	U.ry(-0.2387770712375641, 0)
	U.x(0)
	U.append(get3LLL().control(1), [0,1,2])
	U.x(0)
	U.append(get3LLR().control(1), [0,1,2])
	return U.to_gate()

def get2RL():
	U = QuantumCircuit(3, name="2RL")
	U.ry(-0.04295799881219864, 0)
	U.x(0)
	U.append(get3RLL().control(1), [0,1,2])
	U.x(0)
	U.append(get3RLR().control(1), [0,1,2])
	return U.to_gate()

def get1R():
	U = QuantumCircuit(4, name="1R")
	U.ry(0.5500079393386841, 0)
	U.x(0)
	U.append(get2RL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get2RR().control(1), [0,1,2,3])
	return U.to_gate()

startQubit = qubits-outputQubits

'''
for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].h(j)
'''

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].h(j)
circuits[0].append(get0(), [0,1,2,3,4])

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)   # Esto es para pintar el circuit. A mayor reps, más detalla.
#print(expanded)