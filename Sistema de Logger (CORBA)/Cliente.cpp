#include <iostream>
#include <string>
#include <LoggerC.h>   

using namespace std;
using namespace CORBA;

int main(int argc, char* argv[])
{
	if (argc < 2) {
        cerr << "USO: " << argv[0] << "file://<ior_file>" << endl;
        return 1;
    }
	try {
        	// 1. Inicializa ORB
        	ORB_var orb = ORB_init(argc, argv, "ORB");

        	// 2. Obtém referência para o objeto Logger (da IOR)
		Object_ptr tmp_ref = orb->string_to_object(argv[1]);
		Logger::LogServer_var logger = Logger::LogServer::_narrow(tmp_ref);

       		// 3. Chama a operação log() no objeto Logger com os dados apropriados
     		Logger::LogData data;
        	data.severity = Logger::ERROR;
        	data.endereco = "192.168.1.100:8080";
        	data.pid = 1234;
        	data.hora = time(NULL); // Obtém o tempo atual em segundos desde 1970
        	data.msg = "Erro ao conectar ao servidor";

        	logger->log(data);

        	// 4. Altera o valor do atributo verbose conforme necessário
        	logger->verbose(true); // Por exemplo, define verbose como verdadeiro
		
		cout << logger->count();

        	cout << "Operação log() chamada com sucesso." << endl;

        	// 5. Finalizações
        	orb->destroy();
    	} catch (const Exception& e) {
        cerr << "ERRO CORBA: " << e << endl;
   	}

    return 0;
}