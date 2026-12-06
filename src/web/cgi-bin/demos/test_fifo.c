#include <stdio.h>
#include <sys/mman.h> 
#include <fcntl.h> 
#include <unistd.h>
#define _BSD_SOURCE

#define RADIO_TUNER_FAKE_ADC_PINC_OFFSET 0
#define RADIO_TUNER_TUNER_PINC_OFFSET 1
#define RADIO_TUNER_CONTROL_REG_OFFSET 2
#define RADIO_TUNER_TIMER_REG_OFFSET 3
#define RADIO_PERIPH_ADDRESS 0x43c00000

#define FIFO_RESET 6
#define FIFO_OCCUPANCY 7
#define FIFO_DATA 8
#define FIFO_PERIPH_ADDRESS 0x43c10000

// the below code uses a device called /dev/mem to get a pointer to a physical
// address.  We will use this pointer to read/write the custom peripheral
volatile unsigned int * get_a_pointer(unsigned int phys_addr)
{

	int mem_fd = open("/dev/mem", O_RDWR | O_SYNC); 
	void *map_base = mmap(0, 4096, PROT_READ | PROT_WRITE, MAP_SHARED, mem_fd, phys_addr); 
	volatile unsigned int *radio_base = (volatile unsigned int *)map_base; 
	return (radio_base);
}

void radioTuner_tuneRadio(volatile unsigned int *ptrToRadio, float tune_frequency)
{
	float pinc = (-1.0*tune_frequency)*(float)(1<<27)/125.0e6;
	*(ptrToRadio+RADIO_TUNER_TUNER_PINC_OFFSET)=(int)pinc;
}

void radioTuner_setAdcFreq(volatile unsigned int* ptrToRadio, float freq)
{
	float pinc = freq*(float)(1<<27)/125.0e6;
	*(ptrToRadio+RADIO_TUNER_FAKE_ADC_PINC_OFFSET) = (int)pinc;
}

int main()
{

// first, get a pointer to the peripheral base address using /dev/mem and the function mmap
    volatile unsigned int *my_periph = get_a_pointer(RADIO_PERIPH_ADDRESS);	
	volatile unsigned int *my_fifo = get_a_pointer(FIFO_PERIPH_ADDRESS);
	
    printf("\r\n\r\n\r\nLab 11 Milestone 2, Chris Arreza - Radio + Custom FIFO Peripheral\n\r");
    *(my_periph+RADIO_TUNER_CONTROL_REG_OFFSET) = 2; // make sure radio isn't in reset & set FIFO enable
    printf("Tuning Radio to 30MHz\n\r");
    radioTuner_tuneRadio(my_periph,30e6);
	printf("Setting ADC to 30001000Hz\n\r");
	radioTuner_setAdcFreq(my_periph,30.001e6);
	
    printf("reading 10 seconds worth of data now...\r\n");
	unsigned int fifo_count = 0;
	unsigned int fifo_value;
	unsigned int start_time;
    unsigned int stop_time;
	// reset the FIFO first so its empty at the start_time
	*(my_fifo + FIFO_RESET) = 0xA5;
	start_time = *(my_periph+RADIO_TUNER_TIMER_REG_OFFSET);
	while (fifo_count < 480000) {
		if (*(my_fifo + FIFO_OCCUPANCY) > 0) {
			fifo_value = *(my_fifo + FIFO_DATA);
			fifo_count++;
		}
		stop_time = *(my_periph+RADIO_TUNER_TIMER_REG_OFFSET);
	}
	
	float time_spent = ((float)(stop_time - start_time)) / 125000000.0;
	printf("%d words in %f seconds\n", fifo_count, time_spent);
    return 0;
}
