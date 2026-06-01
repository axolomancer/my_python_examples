import argparse 


def main():
    experimentsList = [ 'LocalTest', 'AgentesInc']
    
    description = "Programa de ejecición de experimentos de forma distribuida."
    parser = argparse.ArgumentParser(prog = 'python3 cluster.py',
                                     description = description)
    parser.add_argument( 'action', type=str, choices = ['x', 'p', 'c', 'set'],
                        help = "Acción sobre los experimentos referidos")
    parser.add_argument('target', type=str, choices = experimentsList,
                        help = "Tipo de experimentos referidos")
    parser.add_argument( 'group', type=int, default = -1, 
                        help = "Subgrupo de experimentos")
    parser.add_argument( '--sel', type=int, default = -1, 
                        help = "Selector de experimentos [requeridos con x]")
    parser.add_argument( '--step', type=int, default = -1, 
                        help = "Step [serie] de experimentos [requeridos con x]")
    parser.add_argument( '--log', type=str, default = 'log', 
                        help = "nombre del archivo para el log")
    args = parser.parse_args()
    
    if args.action == "x" and ((args.step == -1) or (args.sel == -1)):
        print("--sel --step required when \'--action x\' is called ")
        parser.print_help()
        return 
    
    sel = 0 if args.action != 'x' else args.sel
    print(args.group)
if __name__ ==  "__main__":

    main()
